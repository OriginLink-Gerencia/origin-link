import { locale, languageTags } from "../lib/i18n";
import { translate } from "../lib/i18n";
import "./forecast.css";
import WeeklyTrend from "../components/WeeklyTrend";
import { useEffect, useState } from "react";
import { Action, Header, Panel, Table } from "../components/UI";
import {
  after,
  dateLabel,
  kg,
  referenceLot,
  visibleLots,
} from "../lib/demo";
import { useDemo } from "../lib/session";
import { summary } from "../lib/plan";
import type { RecommendationDTO } from "../lib/backend";
import { BudgetPanel, PurchaseProposal, RoastConversion } from "../components/Reposicion";

export default function Forecast() {
  const { data, plan, simulate } = useDemo();
  const lots = visibleLots(data).filter((l) => l.available >= l.minimum);
  const [selected, setSelected] = useState<number | undefined>(undefined);
  const [showTable, setShowTable] = useState(false);
  const lot = lots.find((l) => l.id === selected);
  const reference = lot ?? referenceLot(data);
  // Con un lote elegido, el servidor recalcula con su plazo de entrega y su pedido mínimo.
  const [scenario, setScenario] = useState<{ lot: number; rec: RecommendationDTO } | null>(null);
  useEffect(() => {
    if (!lot) return;
    let live = true;
    simulate(lot.days, lot.minimum, lot.sackKg)
      .then((rec) => live && setScenario({ lot: lot.id, rec }))
      .catch(() => live && setScenario(null));
    return () => {
      live = false;
    };
  }, [lot, simulate]);
  const rec = lot && scenario?.lot === lot.id ? scenario.rec : plan.recommendation;
  const f = summary(data, plan, rec);
  const demand = f.demand;
  const history = f.history.slice(-4);
  const projectedValues = f.prediction.values;
  const projected = Array.from({ length: 4 }, (_, i) => ({
    date: after(i * 7, f.first),
    kg: projectedValues[i],
  }));
  const gap = lot ? Math.max(0, lot.days - f.daysStock) : 0;
  const covered = Math.min(f.stock, demand);
  const inbound = Math.min(f.incoming, demand - covered);
  return (
    <div className="forecast-page">
      <Header
        eyebrow={
          translate("Planificación / ") +
          new Date().toLocaleDateString(languageTags[locale()], {
            day: "numeric",
            month: "long",
            year: "numeric",
          })
        }
        title={translate("Pronóstico y reposición")}
      >
        {translate(" Demanda estimada de café verde para las próximas cuatro semanas. ")}
      </Header>
      <div className="forecast-top">
        <section className="decision">
          <small>{translate("Necesidad neta de reposición")}</small>
          <h2>{translate(history.length ? kg(f.need) : "Sin historial")}</h2>
          <p>
            {translate(
              !history.length ? (
                f.prediction.reason
              ) : !f.need ? (
                "La cobertura prevista alcanza para el periodo."
              ) : (
                <>
                  Fecha límite sugerida <strong>{dateLabel(f.date)}</strong>
                </>
              ),
            )}
          </p>
          <dl className="decision-factors">
            <div>
              <dt>{translate("Consumo semanal")}</dt>
              <dd>{translate(kg(f.mean))}</dd>
            </div>
            <div>
              <dt>{translate("Cobertura en almacén")}</dt>
              <dd>
                {translate(f.daysStock)}
                {translate(" días")}
              </dd>
            </div>
          </dl>
          <Action to="/lotes?comparar=1">
            {translate("Comparar lotes disponibles →")}
          </Action>
        </section>
        <Panel title={translate("Balance de abastecimiento")}>
          <div className="balance-total">
            <span>{translate("Demanda prevista")}</span>
            <strong>{translate(kg(demand))}</strong>
          </div>
          <div className="coverage-bar" aria-hidden="true">
            {translate(
              [covered, inbound, Math.max(0, demand - covered - inbound)].map(
                (v, i) => (
                  <i
                    key={i}
                    style={{ width: (demand ? (v / demand) * 100 : 0) + "%" }}
                  />
                ),
              ),
            )}
          </div>
          <dl className="balance-ledger">
            {translate(
              [
                ["Existencias actuales", kg(f.stock)],
                ["Compras por recibir", kg(f.incoming)],
                ["Pendiente de cubrir", kg(f.gap)],
              ].map(([label, v]) => (
                <div key={label}>
                  <dt>{label}</dt>
                  <dd>{v}</dd>
                </div>
              )),
            )}
          </dl>
          <p className="forecast-note">
            {translate(
              " El saldo descuenta las existencias y las compras con entrega prevista dentro de 28 días. La recomendación usa el plazo de entrega y dos semanas de cobertura. ",
            )}
          </p>
        </Panel>
      </div>
      <PurchaseProposal rec={rec} />
      <BudgetPanel rec={rec} />
      <section className="panel forecast-trend">
        <header className="trend-head">
          <div>
            <h2>{translate("Consumo semanal")}</h2>
            <p>
              {translate("Kilos por semana · ")}
              {translate(f.prediction.method)}
            </p>
          </div>
          <div
            className="view-switch"
            role="group"
            aria-label={translate("Vista del consumo")}
          >
            <button
              type="button"
              aria-pressed={!showTable}
              onClick={() => setShowTable(false)}
            >
              {translate(" Gráfico ")}
            </button>
            <button
              type="button"
              aria-pressed={showTable}
              onClick={() => setShowTable(true)}
            >
              {translate(" Tabla ")}
            </button>
          </div>
        </header>
        {translate(
          showTable ? (
            <Table labels={["Semana del", "Serie", "Consumo (kg)"]}>
              {[...history, ...(history.length ? projected : [])].map(
                (w, i) => (
                  <tr key={w.date}>
                    <td>{dateLabel(w.date)}</td>
                    <td>
                      {i < history.length ? "Historial" : "Pronóstico"}
                    </td>
                    <td>{w.kg.toLocaleString(languageTags[locale()])}</td>
                  </tr>
                ),
              )}
            </Table>
          ) : (
            <WeeklyTrend
              history={history}
              projected={history.length ? projected : []}
            />
          ),
        )}
      </section>
      <Panel title={translate("Método y evaluación")}>
        <p>
          <strong>{translate(f.prediction.method)}</strong>
          {translate(" · ")}
          {translate(f.prediction.reason)}
        </p>
        {f.prediction.mape !== null && (
          <p>
            {translate("Error de referencia (MAPE) sobre tus últimas semanas: ")}
            <strong>
              {f.prediction.mape.toLocaleString(languageTags[locale()], {
                maximumFractionDigits: 1,
              })}{" "}
              %
            </strong>
            .
          </p>
        )}
        <details>
          <summary>{translate("Resultados del Project Charter")}</summary>
          <p>
            {translate(
              " El ensayo global documentado con cuatro tostadoras sintéticas obtuvo un MAPE de 9,00 % con TCN y 12,37 % con promedio móvil a cuatro semanas. A una semana obtuvo 8,85 % y 8,86 %. ",
            )}
          </p>
        </details>
      </Panel>
      <RoastConversion />
      <Panel title={translate("Simular el plazo de reposición")}>
        <p>
          {translate(" Referencia de cálculo:")}
          {translate(" ")}
          {translate(reference ? reference.code : "Sin compras previas")}
          {translate(" · ")}
          {translate(f.days)}
          {translate(" días de entrega · ")}
          {translate(kg(f.minimum))}
          {translate(" de mínimo · 2 semanas de cobertura. ")}
        </p>
        {translate(
          lots.length ? (
            <>
              <div className="scenario">
                <label>
                  Condiciones de referencia
                  <select
                    value={selected ?? ""}
                    onChange={(e) =>
                      setSelected(e.target.value ? +e.target.value : undefined)
                    }
                  >
                    <option value="">
                      Condiciones de la última compra o del piloto
                    </option>
                    {lots.map((l) => (
                      <option key={l.id} value={l.id}>
                        {l.code} · {l.variety} · {l.days} días
                      </option>
                    ))}
                  </select>
                </label>
                {lot && (
                  <dl className="scenario-data">
                    <div>
                      <dt>Disponible</dt>
                      <dd>{kg(lot.available)}</dd>
                    </div>
                    <div>
                      <dt>Pedido mínimo</dt>
                      <dd>{kg(lot.minimum)}</dd>
                    </div>
                    <div>
                      <dt>Si compras hoy, llega el</dt>
                      <dd>{dateLabel(after(lot.days))}</dd>
                    </div>
                  </dl>
                )}
              </div>
              {lot && (
                <>
                  <p role="status" className="scenario-result">
                    {!f.need
                      ? "No necesitas reponer para cubrir la demanda estimada."
                      : gap
                        ? "El plazo de " +
                          lot.days +
                          " días supera en " +
                          gap +
                          " " +
                          (gap === 1 ? "día" : "días") +
                          " la cobertura del stock actual. Revisa las entregas pendientes antes de confirmar."
                        : "El plazo de entrega cabe dentro de la cobertura actual. Puedes registrar la compra hasta el " +
                          dateLabel(f.date) +
                          "."}{" "}
                    {f.need > lot.available &&
                      "Este lote cubre solo una parte de la reposición."}
                  </p>
                  <Action secondary to={"/lotes/" + lot.id}>
                    Revisar ficha de {lot.code} →
                  </Action>
                </>
              )}
            </>
          ) : (
            <p>
              No hay lotes vinculados con cantidad suficiente para el pedido
              mínimo.
            </p>
          ),
        )}
      </Panel>
    </div>
  );
}
