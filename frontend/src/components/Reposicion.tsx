import { useCallback, useEffect, useState } from "react";
import { translate } from "../lib/i18n";
import { ApiError, request } from "../lib/http";
import { dateLabel, kg, money } from "../lib/demo";
import type { RecommendationDTO } from "../lib/backend";
import { Panel } from "./UI";

/** J1: la necesidad convertida a la presentación del proveedor, con el excedente en kilos. */
export function PurchaseProposal({ rec }: { rec: RecommendationDTO | null }) {
  const p = rec?.propuesta_sacos;
  if (!p) return null;
  return (
    <Panel title={translate("Propuesta de compra por sacos")}>
      <p>
        {translate("Faltan")} <strong>{kg(p.faltante_kg)}</strong>. {translate("El proveedor vende en sacos de")} {kg(p.peso_saco_kg)}:{" "}
        {translate("conviene pedir")}{" "}
        <strong>
          {p.sacos} {translate(p.sacos === 1 ? "saco" : "sacos")}
        </strong>{" "}
        ({kg(p.kg_a_comprar)}).
      </p>
      <dl className="balance-ledger">
        {[
          ["Necesidad calculada", kg(p.faltante_kg)],
          ["Compra en sacos", p.sacos + " × " + kg(p.peso_saco_kg) + " = " + kg(p.kg_a_comprar)],
          ["Excedente de la compra", kg(p.excedente_kg)],
        ].map(([label, value]) => (
          <div key={label}>
            <dt>{translate(label)}</dt>
            <dd>{value}</dd>
          </div>
        ))}
      </dl>
    </Panel>
  );
}

/** G4: valoriza lo sugerido con los precios de compras recientes. Siempre se presenta como estimado. */
export function BudgetPanel({ rec }: { rec: RecommendationDTO | null }) {
  const b = rec?.presupuesto;
  if (!b) return null;
  return (
    <Panel title={translate("Presupuesto estimado de la reposición")}>
      <p>
        <strong>
          {translate("Estimado")}: {money(b.total)}
        </strong>{" "}
        ({b.moneda === "PEN" ? translate("soles") : b.moneda}) · {translate("precios de compras del")}{" "}
        {b.periodo_desde ? dateLabel(b.periodo_desde) : ""} {translate("al")} {b.periodo_hasta ? dateLabel(b.periodo_hasta) : ""}
      </p>
      <table>
        <thead>
          <tr>
            <th>{translate("Tipo de grano")}</th>
            <th>{translate("Kilos")}</th>
            <th>{translate("Precio promedio por kg")}</th>
            <th>{translate("Importe estimado")}</th>
          </tr>
        </thead>
        <tbody>
          {b.por_tipo.map((fila) => (
            <tr key={fila.tipo_grano}>
              <td>{fila.tipo_grano}</td>
              <td>{kg(fila.kg)}</td>
              <td>{money(fila.precio_promedio_kg)}</td>
              <td>{money(fila.importe)}</td>
            </tr>
          ))}
        </tbody>
      </table>
      <p className="forecast-note">{translate(b.nota)}</p>
    </Panel>
  );
}

type Conversion = { id: number; kg_tostado: number; rendimiento: number; kg_verde: number };

/** J2: del pedido en café tostado al café verde que hay que comprar, guardando el rendimiento usado. */
export function RoastConversion() {
  const [yieldPct, setYieldPct] = useState(80),
    [history, setHistory] = useState<Conversion[]>([]),
    [message, setMessage] = useState(""),
    [result, setResult] = useState<Conversion | null>(null);
  const load = useCallback(async () => {
    try {
      const [config, rows] = await Promise.all([
        request<{ rendimiento_tostado: number }>("/configuracion"),
        request<Conversion[]>("/conversiones-tostado"),
      ]);
      setYieldPct(Math.round(config.rendimiento_tostado * 1000) / 10);
      setHistory(rows);
    } catch {
      /* sin sesión de tostador: el panel no se usa */
    }
  }, []);
  useEffect(() => {
    void load();
  }, [load]);
  const fail = (error: unknown) => setMessage(error instanceof ApiError ? error.message : "No se pudo completar la acción.");

  async function convert(form: HTMLFormElement) {
    const roasted = +(new FormData(form).get("roasted") as string);
    try {
      const row = await request<Conversion>("/conversiones-tostado", { method: "POST", body: { kg_tostado: roasted, rendimiento: yieldPct / 100 } });
      setResult(row);
      setMessage("");
      await load();
    } catch (error) {
      fail(error);
    }
  }
  async function saveDefault() {
    try {
      await request("/configuracion", { method: "PUT", body: { rendimiento_tostado: yieldPct / 100 } });
      setMessage("Rendimiento guardado como predeterminado.");
    } catch (error) {
      fail(error);
    }
  }
  return (
    <Panel title={translate("Del pedido tostado al café verde")}>
      <p>
        {translate("El café pierde peso al tostarse. Indica cuántos kilos tostados te piden y el sistema calcula el café verde que debes comprar: verde = tostado ÷ rendimiento.")}
      </p>
      <form
        onSubmit={(e) => {
          e.preventDefault();
          void convert(e.currentTarget);
        }}
      >
        <div className="fields">
          <label>
            {translate("Pedido tostado (kg)")}
            <input name="roasted" type="number" min="0.01" step="0.01" required />
          </label>
          <label>
            {translate("Rendimiento del tostado (%)")}
            <input type="number" min="50" max="100" step="0.1" value={yieldPct} onChange={(e) => setYieldPct(+e.target.value)} required />
          </label>
        </div>
        <button>{translate("Calcular café verde")}</button>{" "}
        <button type="button" className="secondary" onClick={() => void saveDefault()}>
          {translate("Guardar rendimiento como predeterminado")}
        </button>
      </form>
      {result && (
        <p role="status">
          <strong>
            {kg(result.kg_tostado)} {translate("tostados")} → {kg(result.kg_verde)} {translate("de café verde")}
          </strong>{" "}
          ({translate("con un rendimiento de")} {Math.round(result.rendimiento * 1000) / 10} %)
        </p>
      )}
      {message && <p role="status">{translate(message)}</p>}
      {history.length > 0 && (
        <details>
          <summary>{translate("Cálculos guardados")}</summary>
          <ul>
            {history.map((row) => (
              <li key={row.id}>
                {kg(row.kg_tostado)} → {kg(row.kg_verde)} · {translate("rendimiento")} {Math.round(row.rendimiento * 1000) / 10} %
              </li>
            ))}
          </ul>
        </details>
      )}
    </Panel>
  );
}
