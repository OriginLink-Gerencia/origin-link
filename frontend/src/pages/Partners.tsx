import { locale, languageTags, translate } from "../lib/i18n";
import { useState } from "react";
import { performance } from "../lib/performance";
import { Action, Header, Panel, Table } from "../components/UI";
import { dateLabel, kg, pending, received, type Supplier } from "../lib/demo";
import { values } from "../lib/form";
import { useDemo } from "../lib/session";

function DirectoryForm({ entry }: { entry?: Supplier }) {
  const s = useDemo();
  return (
    <details>
      <summary>
        {translate(entry ? "Editar contacto" : "Registrar proveedor")}
      </summary>
      <form
        onSubmit={(e) => {
          e.preventDefault();
          const form = e.currentTarget,
            v = values(form);
          void s
            .saveSupplier({
              ...entry,
              id: entry?.id ?? 0,
              linked: entry?.linked ?? false,
              invited: entry?.invited ?? false,
              name: v.name.trim(),
              region: v.region.trim(),
              contact: v.contact.trim(),
              phone: v.phone.trim(),
              email: v.email.trim().toLowerCase(),
            })
            .then((ok) => {
              if (!ok) return;
              form.closest("details")?.removeAttribute("open");
              if (!entry) form.reset();
            });
        }}
      >
        <div className="fields">
          {translate(
            (
              [
                ["name", "Nombre del proveedor"],
                ["region", "Región de origen"],
                ["contact", "Persona de contacto"],
                ["email", "Correo de contacto"],
                ["phone", "Teléfono"],
              ] as const
            ).map(([key, label]) => (
              <label key={key}>
                {label}
                <input
                  name={key}
                  defaultValue={entry?.[key]}
                  required={key === "name"}
                  pattern={key === "name" ? ".*\\S.*" : undefined}
                  type={
                    key === "email" ? "email" : key === "phone" ? "tel" : "text"
                  }
                  readOnly={
                    key === "email" &&
                    Boolean(
                      entry?.linked ||
                      (entry?.invited && (entry.expires ?? 0) > Date.now()),
                    )
                  }
                />
              </label>
            )),
          )}
        </div>
        <button>{translate("Guardar proveedor")}</button>
      </form>
    </details>
  );
}
function DirectoryCard({ p }: { p: Supplier }) {
  const s = useDemo(),
    [copy, setCopy] = useState(""),
    active = p.invited && (p.expires ?? 0) > Date.now(),
    url =
      window.location.origin +
      "/invitacion?token=" +
      encodeURIComponent(p.token ?? "");
  const orders = s.data.orders.filter(
      (o) => s.data.lots.find((l) => l.id === o.lot)?.supplier === p.id,
    ),
    stats = performance(orders);
  return (
    <article className="network-card">
      <header>
        <div>
          <small>{translate(p.region)}</small>
          <h3>{translate(p.name)}</h3>
        </div>
        <span className="tag">
          {translate(
            p.linked ? "Vinculado" : p.pending ? "Pendiente de aprobación" : active ? "Invitado" : "Sin vincular",
          )}
        </span>
      </header>
      {translate(
        (p.contact || p.email || p.phone) && (
          <p>{[p.contact, p.email, p.phone].filter(Boolean).join(" · ")}</p>
        ),
      )}
      {translate(
        stats ? (
          <p>
            {stats.weight} de kilos recibidos · {stats.onTime} de entregas a
            tiempo · {stats.count} compras recibidas
          </p>
        ) : (
          <p>Sin entregas completadas para calcular el cumplimiento.</p>
        ),
      )}
      <div className="network-actions">
        {translate(
          p.linked ? (
            <Action secondary to={"/lotes?proveedor=" + p.id}>
              Ver lotes
            </Action>
          ) : p.pending ? (
            <p>El proveedor aceptó. Podrás ver sus lotes y comprar cuando apruebe tu solicitud.</p>
          ) : !active ? (
            <button onClick={() => void s.invite(p.id)}>
              Invitar proveedor
            </button>
          ) : null,
        )}
        <Action secondary to={"/compras?proveedor=" + p.id}>
          {translate(" Historial de compras ")}
        </Action>
      </div>
      {active && (
        <div className="invite-link">
          <label>
            {translate("Enlace vigente hasta el")}{" "}
            {new Date(p.expires!).toLocaleDateString(languageTags[locale()])}
            <input readOnly value={url} onFocus={(e) => e.target.select()} />
          </label>
          <button
            className="secondary"
            onClick={async () => {
              try {
                await navigator.clipboard.writeText(url);
                setCopy("Enlace copiado.");
              } catch {
                setCopy("Selecciona el enlace para copiarlo.");
              }
            }}
          >
            {translate("Copiar enlace")}
          </button>
          <span role="status">{translate(copy)}</span>
        </div>
      )}
      <DirectoryForm entry={p} />
    </article>
  );
}
export default function Partners() {
  const s = useDemo();
  if (s.role === "tostadora")
    return (
      <>
        <Header eyebrow={s.name} title={translate("Proveedores")}>
          {translate(
            " Tu directorio de abastecimiento y el cumplimiento de las entregas. ",
          )}
        </Header>
        <section className="panel">
          <DirectoryForm />
        </section>
        <Panel title={translate("Directorio privado")}>
          {translate(
            !s.data.suppliers.length ? (
              <p>Aún no has registrado proveedores.</p>
            ) : (
              <div className="network-list">
                {s.data.suppliers.map((p) => (
                  <DirectoryCard key={p.id} p={p} />
                ))}
              </div>
            ),
          )}
        </Panel>
      </>
    );
  const active = s.relations.filter((r) => r.entry.linked),
    requests = s.relations.filter((r) => r.entry.pending),
    invitations = s.relations.filter((r) => !r.entry.linked && !r.entry.pending);
  return (
    <>
      <Header eyebrow={s.name} title={translate("Vínculos y pedidos")}>
        {translate(
          " Consulta las tostadoras que reciben tu café y sigue sus pedidos. ",
        )}
      </Header>
      <Panel title={"Tostadoras vinculadas (" + active.length + ")"}>
        <div className="network-list">
          {translate(
            active.map((r) => (
              <article className="network-card" key={r.id}>
                <header>
                  <div>
                    <small>{r.region}</small>
                    <h3>{r.name}</h3>
                  </div>
                  <span className="tag">Vínculo activo</span>
                </header>
                <p>
                  {s.data.orders.filter((o) => o.roaster === r.name).length}{" "}
                  pedidos registrados
                </p>
              </article>
            )),
          )}
        </div>
        {translate(
          !active.length && <p>Aún no tienes tostadoras vinculadas.</p>,
        )}
      </Panel>
      <Panel title={"Solicitudes de compradores por aprobar (" + requests.length + ")"}>
        {translate(
          !requests.length ? (
            <p>No tienes solicitudes pendientes. Un comprador solo ve tus lotes y puede comprarlos cuando lo apruebas.</p>
          ) : (
            <p>Verifica quién es el comprador antes de habilitarlo: hasta que lo apruebes no ve tus lotes ni puede comprarlos.</p>
          ),
        )}
        <div className="network-list">
          {requests.map((r) => (
            <article className="network-card" key={r.buyer.link}>
              <header>
                <div>
                  <small>{r.region}</small>
                  <h3>{r.name}</h3>
                </div>
                <span className="tag">{translate("Pendiente de aprobación")}</span>
              </header>
              <p>
                {[r.buyer.ruc && "RUC " + r.buyer.ruc, r.buyer.contact, r.buyer.email].filter(Boolean).join(" · ") ||
                  translate("Sin datos de contacto")}
              </p>
              <div className="network-actions">
                <button onClick={() => void s.resolveBuyer(r.buyer.link, true)}>{translate("Aprobar comprador")}</button>
                <button className="secondary" onClick={() => void s.resolveBuyer(r.buyer.link, false)}>
                  {translate("Rechazar")}
                </button>
              </div>
            </article>
          ))}
        </div>
      </Panel>
      <Panel title={translate("Invitaciones pendientes")}>
        {!invitations.length && (
          <p>{translate("No tienes invitaciones pendientes.")}</p>
        )}
        {invitations.map((r) => (
          <div className="item" key={r.entry.token}>
            <div>
              <strong>{r.name}</strong>
              <small>
                {translate("Invitación vigente hasta el")}{" "}
                {new Date(r.entry.expires!).toLocaleDateString(
                  languageTags[locale()],
                )}
              </small>
            </div>
            <button onClick={() => s.acceptLink(r.entry.token!)}>
              {translate("Aceptar invitación")}
            </button>
          </div>
        ))}
      </Panel>
      <Panel title={translate("Pedidos de mis tostadoras")}>
        {translate(
          !s.data.orders.length ? (
            <p>Aún no hay pedidos de tus lotes.</p>
          ) : (
            <Table
              labels={[
                "Compra",
                "Tostadora",
                "Lote",
                "Fecha de compra",
                "Entrega acordada",
                "Acordado",
                "Recibido",
                "Por entregar",
                "Estado",
              ]}
            >
              {s.data.orders.map((o) => (
                <tr key={o.id}>
                  <td>#{o.id}</td>
                  <td>{o.roaster}</td>
                  <td>{s.data.lots.find((l) => l.id === o.lot)?.code}</td>
                  <td>{dateLabel(o.date)}</td>
                  <td>{dateLabel(o.due)}</td>
                  <td>{kg(o.kg)}</td>
                  <td>{kg(received(o))}</td>
                  <td>{kg(pending(o))}</td>
                  <td>{o.status ?? (o.closed ? "Cerrada" : "Pendiente")}</td>
                </tr>
              ))}
            </Table>
          ),
        )}
      </Panel>
    </>
  );
}
