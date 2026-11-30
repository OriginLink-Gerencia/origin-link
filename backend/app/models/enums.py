"""Valores permitidos (se guardan como texto en la base de datos)."""

import enum


class TipoOrganizacion(enum.StrEnum):
    TOSTADOR = "TOSTADOR"
    PROVEEDOR = "PROVEEDOR"  # empresa productora o cooperativa


class EstadoVinculo(enum.StrEnum):
    SIN_VINCULAR = "SIN_VINCULAR"
    INVITADO = "INVITADO"
    PENDIENTE = "PENDIENTE"  # A1: el proveedor aceptó, falta que apruebe al comprador
    VINCULADO = "VINCULADO"


class ProcesoCafe(enum.StrEnum):
    LAVADO = "LAVADO"
    NATURAL = "NATURAL"
    HONEY = "HONEY"
    ANAEROBICO = "ANAEROBICO"
    FERM_PROLONGADA = "FERM_PROLONGADA"  # fermentación prolongada
    OTRO = "OTRO"


class EstadoCompra(enum.StrEnum):
    PENDIENTE = "PENDIENTE"  # pendiente de recepción
    RECIBIDA = "RECIBIDA"
    ANULADA = "ANULADA"


class TipoMovimiento(enum.StrEnum):
    ENTRADA = "ENTRADA"  # se genera al registrar una recepción
    CONSUMO = "CONSUMO"  # café verde usado en el tostado
    MERMA = "MERMA"
    AJUSTE = "AJUSTE"  # conteo físico; cantidad con signo y motivo obligatorio


class OrigenConsumo(enum.StrEnum):
    IMPORTADO = "IMPORTADO"  # HU-18: cargado desde CSV/Excel


class EscalaLote(enum.StrEnum):
    """Á5: la categoría la indica quien registra el lote; los límites en kg se acordarán con los proveedores."""

    NANOLOTE = "NANOLOTE"
    LOTE_GRANDE = "LOTE_GRANDE"
    LOTE_MASIVO = "LOTE_MASIVO"


class TipoDocumento(enum.StrEnum):
    FICHA_TECNICA = "FICHA_TECNICA"
    ANALISIS_CALIDAD = "ANALISIS_CALIDAD"
    GUIA_TRANSPORTE = "GUIA_TRANSPORTE"
    CERTIFICACION = "CERTIFICACION"
    TRAZABILIDAD = "TRAZABILIDAD"
    OTRO = "OTRO"
