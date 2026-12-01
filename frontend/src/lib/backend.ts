// Respuestas de la API (backend/app/schemas) y su conversión a los tipos que usa la interfaz (lib/demo.ts).
import type { Lot, Movement, Order, Supplier, Week } from "./demo";

export type Process = "LAVADO" | "HONEY" | "NATURAL" | "ANAEROBICO" | "FERM_PROLONGADA" | "OTRO";
export const processLabels: Record<Process, string> = {
  LAVADO: "Lavado",
  HONEY: "Honey",
  NATURAL: "Natural",
  ANAEROBICO: "Anaeróbico",
  FERM_PROLONGADA: "Fermentación prolongada",
  OTRO: "Otro",
};
export const processCodes = Object.fromEntries(Object.entries(processLabels).map(([k, v]) => [v, k])) as Record<string, Process>;

export type Scale = "NANOLOTE" | "LOTE_GRANDE" | "LOTE_MASIVO";
export const scaleLabels: Record<Scale, string> = { NANOLOTE: "Nanolote", LOTE_GRANDE: "Lote grande", LOTE_MASIVO: "Lote masivo" };
export const scaleCodes = Object.fromEntries(Object.entries(scaleLabels).map(([k, v]) => [v, k])) as Record<string, Scale>;

export type SupplierDTO = {
  id: number;
  nombre: string;
  region: string | null;
  contacto_nombre: string | null;
  contacto_telefono: string | null;
  contacto_email: string | null;
  estado_vinculo: "SIN_VINCULAR" | "INVITADO" | "PENDIENTE" | "VINCULADO";
  invitacion_vigente: { token: string; expira_en: string } | null;
};
export type LotDTO = {
  id: number;
  proveedor_id: number | null;
  proveedor_nombre: string;
  registrado_por_tostador: boolean;
  codigo: string;
  codigo_proveedor?: string | null;
  region: string;
  zona?: string | null;
  finca: string | null;
  variedad: string;
  proceso: Process;
  proceso_detalle?: string | null;
  cosecha: string;
  altitud_msnm: number | null;
  caracteristicas: string | null;
  humedad_pct?: number | null;
  actividad_agua?: number | null;
  densidad?: number | null;
  densidad_unidad?: string | null;
  puntaje_cata?: number | null;
  escala?: Scale | null;
  peso_saco_kg?: number | null;
  moneda?: string;
  cantidad_disponible_kg: number;
  precio_kg: number;
  cantidad_minima_kg: number;
  plazo_entrega_dias: number;
  actualizado_en: string;
};
export type PurchaseDTO = {
  id: number;
  lote_id: number;
  cantidad_kg: number;
  precio_kg: number;
  moneda?: string;
  tipo_cambio?: number;
  igv_aplica?: boolean;
  igv_porcentaje?: number;
  igv_monto?: number;
  total_con_igv?: number;
  total_pen?: number;
  fecha_compra: string;
  fecha_entrega_acordada: string;
  estado: "PENDIENTE" | "RECIBIDA" | "ANULADA";
  recepcion: {
    fecha_recepcion: string;
    cantidad_recibida_kg: number;
    observaciones: string | null;
    precio_final_kg?: number;
    motivo_variacion_precio?: string | null;
    puntaje_cata?: number | null;
    notas_sabor?: string | null;
    notas_aroma?: string | null;
    humedad_pct?: number | null;
    actividad_agua?: number | null;
    resultados_laboratorio?: string | null;
  } | null;
  advertencia: string | null;
};
export type MovementDTO = {
  id: number;
  lote_id: number;
  tipo: "ENTRADA" | "CONSUMO" | "MERMA" | "AJUSTE";
  cantidad_kg: number;
  fecha: string;
  motivo: string | null;
  compra_id?: number | null;
};
export type ReceivedOrderDTO = {
  id: number;
  tostador: string;
  lote_id: number;
  cantidad_kg: number;
  recibido_kg: number;
  fecha_compra: string;
  fecha_entrega_acordada: string;
  estado: "PENDIENTE" | "RECIBIDA" | "ANULADA";
};
export type Point = { semana: string; kg: number };
export type ForecastDTO = {
  metodo: "TCN" | "PROMEDIO_MOVIL";
  motivo_metodo: string | null;
  historial: Point[];
  pronostico: Point[];
  mape_referencia: number | null;
};
export type RecommendationDTO = {
  fecha_limite_compra: string;
  cantidad_sugerida_kg: number;
  semanas_cobertura_actual: number;
  dias_cobertura_actual: number | null;
  factores: {
    existencias_kg: number;
    plazo_entrega_dias: number;
    semanas_cobertura: number;
    cantidad_minima_kg: number;
    metodo_pronostico: "TCN" | "PROMEDIO_MOVIL";
  };
  explicacion: string;
  propuesta_sacos?: {
    faltante_kg: number;
    peso_saco_kg: number;
    sacos: number;
    kg_a_comprar: number;
    excedente_kg: number;
  } | null;
  presupuesto?: {
    estimado: boolean;
    moneda: string;
    periodo_desde: string | null;
    periodo_hasta: string | null;
    total: number;
    por_tipo: { tipo_grano: string; kg: number; precio_promedio_kg: number; importe: number }[];
    nota: string;
  } | null;
};
export type AlertDTO = {
  tipo: "STOCK_BAJO" | "COMPRA_PROXIMA";
  mensaje: string;
  semanas_cobertura_restantes: number;
  fecha_limite_compra: string;
};

export const toSupplier = (p: SupplierDTO): Supplier => ({
  id: p.id,
  name: p.nombre,
  region: p.region ?? "",
  linked: p.estado_vinculo === "VINCULADO",
  invited: p.estado_vinculo === "INVITADO",
  pending: p.estado_vinculo === "PENDIENTE",
  email: p.contacto_email ?? undefined,
  contact: p.contacto_nombre ?? undefined,
  phone: p.contacto_telefono ?? undefined,
  token: p.invitacion_vigente?.token,
  expires: p.invitacion_vigente ? Date.parse(p.invitacion_vigente.expira_en) : undefined,
});

/** `own` es el id con el que la interfaz agrupa los lotes de una cooperativa (el de su organización). */
export const toLot = (l: LotDTO, own: number): Lot => ({
  id: l.id,
  supplier: l.proveedor_id ?? own,
  owner: l.registrado_por_tostador ? own : undefined,
  code: l.codigo,
  providerCode: l.codigo_proveedor ?? undefined,
  zone: l.zona ?? undefined,
  processDetail: l.proceso_detalle ?? undefined,
  moisture: l.humedad_pct ?? undefined,
  waterActivity: l.actividad_agua ?? undefined,
  density: l.densidad ?? undefined,
  densityUnit: l.densidad_unidad ?? undefined,
  score: l.puntaje_cata ?? undefined,
  scale: l.escala ? scaleLabels[l.escala] : undefined,
  sackKg: l.peso_saco_kg ?? undefined,
  currency: l.moneda ?? "PEN",
  region: l.region,
  farm: l.finca ?? "",
  variety: l.variedad,
  process: processLabels[l.proceso] ?? l.proceso,
  harvest: Number(l.cosecha) || new Date().getFullYear(),
  altitude: l.altitud_msnm ?? 0,
  price: l.precio_kg,
  available: l.cantidad_disponible_kg,
  minimum: l.cantidad_minima_kg,
  days: l.plazo_entrega_dias,
  notes: l.caracteristicas ?? "",
  updated: l.actualizado_en.slice(0, 10),
});

export const toOrder = (c: PurchaseDTO): Order => ({
  id: c.id,
  lot: c.lote_id,
  kg: c.cantidad_kg,
  price: c.precio_kg,
  date: c.fecha_compra,
  due: c.fecha_entrega_acordada,
  receipts: c.recepcion
    ? [
        {
          date: c.recepcion.fecha_recepcion,
          kg: c.recepcion.cantidad_recibida_kg,
          note: c.recepcion.observaciones ?? "",
          finalPrice: c.recepcion.precio_final_kg ?? c.precio_kg,
          priceReason: c.recepcion.motivo_variacion_precio ?? undefined,
          score: c.recepcion.puntaje_cata ?? undefined,
          flavor: c.recepcion.notas_sabor ?? undefined,
          aroma: c.recepcion.notas_aroma ?? undefined,
          moisture: c.recepcion.humedad_pct ?? undefined,
          waterActivity: c.recepcion.actividad_agua ?? undefined,
          lab: c.recepcion.resultados_laboratorio ?? undefined,
        },
      ]
    : [],
  closed: c.estado !== "PENDIENTE",
  currency: c.moneda ?? "PEN",
  rate: c.tipo_cambio ?? 1,
  vatApplies: c.igv_aplica ?? false,
  vatPct: c.igv_porcentaje ?? 18,
  vat: c.igv_monto ?? 0,
  totalWithVat: c.total_con_igv ?? c.cantidad_kg * c.precio_kg,
  totalPen: c.total_pen ?? c.cantidad_kg * c.precio_kg,
});

export const toReceivedOrder = (p: ReceivedOrderDTO): Order => ({
  id: p.id,
  lot: p.lote_id,
  kg: p.cantidad_kg,
  price: 0,
  date: p.fecha_compra,
  due: p.fecha_entrega_acordada,
  receipts: p.recibido_kg > 0 ? [{ date: p.fecha_entrega_acordada, kg: p.recibido_kg, note: "" }] : [],
  closed: p.estado !== "PENDIENTE",
  status: p.estado.charAt(0) + p.estado.slice(1).toLowerCase(),
  roaster: p.tostador,
});

const kinds = { ENTRADA: "Entrada", CONSUMO: "Consumo", MERMA: "Merma", AJUSTE: "Ajuste" } as const;
export const toMovement = (m: MovementDTO): Movement => ({
  id: m.id,
  lot: m.lote_id,
  kind: kinds[m.tipo],
  kg: m.cantidad_kg,
  date: m.fecha,
  note: m.motivo ?? "",
  order: m.compra_id ?? undefined,
});
export const movementCodes = { Consumo: "CONSUMO", Merma: "MERMA", Ajuste: "AJUSTE" } as const;

export const toWeek = (p: Point): Week => ({ date: p.semana, kg: p.kg });
