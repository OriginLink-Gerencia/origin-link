import { useCallback, useEffect, useState } from "react";
import { API_URL } from "../appConfig";
import { translate } from "../lib/i18n";
import { ApiError, request, token } from "../lib/http";
import { Panel } from "./UI";

type Doc = {
  id: number;
  tipo: string;
  nombre_archivo: string;
  tamano_bytes: number;
  subido_por: string;
  propio: boolean;
};
const types: Record<string, string> = {
  FICHA_TECNICA: "Ficha técnica",
  ANALISIS_CALIDAD: "Análisis de calidad",
  GUIA_TRANSPORTE: "Guía de transporte",
  CERTIFICACION: "Certificación",
  TRAZABILIDAD: "Respaldo de trazabilidad",
  OTRO: "Otro",
};
const size = (bytes: number) => (bytes >= 1048576 ? (bytes / 1048576).toFixed(1) + " MB" : Math.max(1, Math.round(bytes / 1024)) + " KB");

/** HU-12 y G3: documentos del lote. El proveedor adjunta fichas y análisis; el tostador, guías y respaldos propios. */
export default function LotDocuments({ lotId }: { lotId: number }) {
  const [docs, setDocs] = useState<Doc[]>([]),
    [message, setMessage] = useState(""),
    [busy, setBusy] = useState(false);
  const load = useCallback(async () => {
    try {
      setDocs(await request<Doc[]>("/lotes/" + lotId + "/documentos"));
    } catch (error) {
      setMessage(error instanceof ApiError ? error.message : "No se pudieron cargar los documentos.");
    }
  }, [lotId]);
  useEffect(() => {
    void load();
  }, [load]);

  async function upload(form: HTMLFormElement) {
    const data = new FormData(form);
    if (!(data.get("archivo") as File | null)?.size) {
      setMessage("Elige un archivo para adjuntar.");
      return;
    }
    setBusy(true);
    try {
      await request("/lotes/" + lotId + "/documentos", { method: "POST", form: data });
      form.reset();
      setMessage("Documento guardado.");
      await load();
    } catch (error) {
      setMessage(error instanceof ApiError ? error.message : "No se pudo adjuntar el documento.");
    } finally {
      setBusy(false);
    }
  }
  async function download(doc: Doc) {
    try {
      const response = await fetch(`${API_URL}/api/v1/documentos/${doc.id}/descarga`, {
        headers: { Authorization: "Bearer " + (token.get() ?? "") },
      });
      if (!response.ok) throw new Error();
      const url = URL.createObjectURL(await response.blob()),
        link = document.createElement("a");
      link.href = url;
      link.download = doc.nombre_archivo;
      link.click();
      URL.revokeObjectURL(url);
    } catch {
      setMessage("No se pudo descargar el documento.");
    }
  }
  async function remove(doc: Doc) {
    try {
      await request("/documentos/" + doc.id, { method: "DELETE" });
      await load();
    } catch (error) {
      setMessage(error instanceof ApiError ? error.message : "No se pudo eliminar el documento.");
    }
  }

  return (
    <Panel title={translate("Documentos del lote")}>
      {docs.length === 0 ? (
        <p>{translate("Sin fichas adjuntas.")}</p>
      ) : (
        <ul className="documents">
          {docs.map((doc) => (
            <li key={doc.id}>
              <strong>{translate(types[doc.tipo] ?? doc.tipo)}</strong> · {doc.nombre_archivo} ({size(doc.tamano_bytes)}) ·{" "}
              {doc.subido_por}{" "}
              <button type="button" className="text-action" onClick={() => void download(doc)}>
                {translate("Descargar")}
              </button>
              {doc.propio && (
                <button type="button" className="text-action" onClick={() => void remove(doc)}>
                  {translate("Eliminar")}
                </button>
              )}
            </li>
          ))}
        </ul>
      )}
      <form
        onSubmit={(e) => {
          e.preventDefault();
          void upload(e.currentTarget);
        }}
      >
        <div className="fields">
          <label>
            {translate("Tipo de documento")}
            <select name="tipo" defaultValue="FICHA_TECNICA">
              {Object.entries(types).map(([code, label]) => (
                <option key={code} value={code}>
                  {translate(label)}
                </option>
              ))}
            </select>
          </label>
          <label>
            {translate("Archivo (PDF, imagen, Word, Excel o CSV; hasta 5 MB)")}
            <input name="archivo" type="file" accept=".pdf,.png,.jpg,.jpeg,.docx,.xlsx,.csv" />
          </label>
        </div>
        <button disabled={busy}>{translate("Adjuntar documento")}</button>
      </form>
      {message && <p role="status">{translate(message)}</p>}
    </Panel>
  );
}
