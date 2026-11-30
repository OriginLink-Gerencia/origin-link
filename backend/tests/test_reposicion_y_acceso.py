"""Correcciones de las entrevistas, bloques 2 y 3: sacos (J1), rendimiento (J2), moneda e IGV (J3),
presupuesto estimado (G4) y aprobación del comprador (A1)."""

import datetime as dt
from decimal import Decimal

import pytest

from app.models import Proveedor
from app.models.enums import EstadoVinculo

LOTES = "/api/v1/lotes"
COMPRAS = "/api/v1/compras"
REC = "/api/v1/recomendaciones"


# --- J2: rendimiento del tostado -------------------------------------------------------------------------------


def test_j2_un_pedido_tostado_se_convierte_a_cafe_verde_y_se_guarda_el_rendimiento(como):
    c = como("a")
    r = c.post("/api/v1/conversiones-tostado", json={"kg_tostado": 20, "rendimiento": 0.8})
    assert r.status_code == 201
    assert (r.json()["kg_verde"], r.json()["rendimiento"]) == (25, 0.8)
    assert c.get("/api/v1/conversiones-tostado").json()[0]["kg_verde"] == 25


def test_j2_sin_rendimiento_usa_el_configurado(como):
    c = como("a")
    assert c.get("/api/v1/configuracion").json()["rendimiento_tostado"] == 0.8
    assert c.put("/api/v1/configuracion", json={"rendimiento_tostado": 0.85}).status_code == 200
    r = c.post("/api/v1/conversiones-tostado", json={"kg_tostado": 17})
    assert (r.json()["rendimiento"], r.json()["kg_verde"]) == (0.85, 20)


@pytest.mark.parametrize("rend", [0.3, 1.2, 0])
def test_j2_rendimiento_fuera_de_rango(como, rend):
    assert (
        como("a").post("/api/v1/conversiones-tostado", json={"kg_tostado": 10, "rendimiento": rend}).status_code == 422
    )


def test_j2_la_cooperativa_no_usa_la_conversion(como):
    assert como("coop").post("/api/v1/conversiones-tostado", json={"kg_tostado": 10}).status_code == 403


# --- J3: moneda e IGV ------------------------------------------------------------------------------------------


@pytest.fixture
def lote(como, usuarios, vincular, crear_lote):
    vincular(usuarios["a"].organizacion_id, usuarios["coop"].organizacion_id)
    return crear_lote(
        coop_id=usuarios["coop"].organizacion_id, peso_saco_kg=Decimal(46), moneda="USD", precio_kg=Decimal(9)
    )


def _comprar(c, lote_id, **extra):
    return c.post(
        COMPRAS,
        json={"lote_id": lote_id, "cantidad_kg": 100, "precio_kg": 9, "fecha_compra": "2026-11-20",
              "fecha_entrega_acordada": "2026-11-30", **extra},
    )  # fmt: skip


def test_j3_compra_en_dolares_exige_tipo_de_cambio(como, lote):
    assert _comprar(como("a"), lote.id).status_code == 422  # hereda USD del lote, sin tipo de cambio
    r = _comprar(como("a"), lote.id, tipo_cambio=3.75)
    assert r.status_code == 201, r.text
    c = r.json()
    assert (c["moneda"], c["tipo_cambio"], c["total"], c["igv_monto"], c["total_pen"]) == ("USD", 3.75, 900, 0, 3375)


def test_j3_igv_configurable_por_operacion(como, lote):
    c = _comprar(como("a"), lote.id, tipo_cambio=3.75, igv_aplica=True, igv_porcentaje=18).json()
    assert (c["igv_aplica"], c["igv_monto"], c["total_con_igv"], c["total_pen"]) == (True, 162, 1062, 3982.5)
    sin = _comprar(como("a"), lote.id, moneda="PEN", igv_aplica=False).json()
    assert (sin["moneda"], sin["tipo_cambio"], sin["total_con_igv"]) == ("PEN", 1, 900)


# --- J1 y G4: propuesta por sacos y presupuesto ----------------------------------------------------------------


def _historial(db, org_id, kg=14, semanas=8):
    from app.models import ConsumoHistorico

    lunes = dt.date(2026, 11, 16)
    for i in range(semanas):
        db.add(ConsumoHistorico(tostador_id=org_id, semana=lunes - dt.timedelta(weeks=i), kg_consumidos=Decimal(kg)))
    db.commit()


def test_j1_la_necesidad_se_convierte_en_sacos_con_excedente(como, db, usuarios, lote):
    _historial(db, usuarios["a"].organizacion_id)
    r = como("a").get(REC, params={"plazo_entrega_dias": 10, "cantidad_minima_kg": 0, "peso_saco_kg": 46})
    assert r.status_code == 200, r.text
    p = r.json()["propuesta_sacos"]
    assert p["peso_saco_kg"] == 46 and p["sacos"] >= 1
    assert p["kg_a_comprar"] == p["sacos"] * 46 and p["excedente_kg"] == pytest.approx(
        p["kg_a_comprar"] - p["faltante_kg"]
    )
    assert p["excedente_kg"] < 46  # un saco menos no cubriría lo que falta


def test_j1_ejemplo_del_pdf_faltan_15_kg_y_sacos_de_46():
    from app.services.recomendacion import propuesta_en_sacos

    p = propuesta_en_sacos(Decimal(15), Decimal(0), Decimal(46))
    assert (p.sacos, p.kg_a_comprar, p.excedente_kg) == (1, Decimal("46.00"), Decimal("31.00"))
    assert propuesta_en_sacos(Decimal(15), Decimal(0), None) is None
    assert propuesta_en_sacos(Decimal(0), Decimal(0), Decimal(46)) is None
    assert propuesta_en_sacos(Decimal(15), Decimal(100), Decimal(46)).sacos == 3  # respeta el mínimo del proveedor


def test_g4_presupuesto_por_tipo_de_grano_con_compras_recientes(como, db, usuarios, lote):
    _historial(db, usuarios["a"].organizacion_id)
    _comprar(como("a"), lote.id, tipo_cambio=3.75)  # 100 kg a US$ 9 = S/ 33.75 por kg
    r = como("a").get(REC, params={"plazo_entrega_dias": 10, "cantidad_minima_kg": 0, "peso_saco_kg": 46})
    pres = r.json()["presupuesto"]
    assert pres["estimado"] is True and pres["moneda"] == "PEN"
    assert pres["por_tipo"][0]["precio_promedio_kg"] == 33.75
    assert pres["total"] == pytest.approx(sum(f["importe"] for f in pres["por_tipo"]))
    assert pres["periodo_hasta"] == "2026-11-25" and "estimado" in pres["nota"].lower()


def test_g4_sin_compras_recientes_no_hay_presupuesto(como, db, usuarios):
    _historial(db, usuarios["a"].organizacion_id)
    assert como("a").get(REC).json()["presupuesto"] is None


# --- A1: aprobación del comprador ------------------------------------------------------------------------------


@pytest.fixture
def pendiente(db, usuarios, vincular) -> Proveedor:
    ficha = vincular(usuarios["a"].organizacion_id, usuarios["coop"].organizacion_id)
    ficha.estado_vinculo = EstadoVinculo.PENDIENTE
    db.commit()
    return ficha


def test_a1_un_comprador_pendiente_no_ve_lotes_ni_compra(como, usuarios, pendiente, crear_lote):
    lote = crear_lote(coop_id=usuarios["coop"].organizacion_id)
    assert como("a").get(LOTES).json() == []
    assert _comprar(como("a"), lote.id).status_code == 404
    nuevo = {
        "codigo": "X",
        "region": "Cajamarca",
        "variedad": "Caturra",
        "proceso": "LAVADO",
        "cosecha": "2026",
        "cantidad_disponible_kg": 10,
        "precio_kg": 5,
    }
    assert como("coop").post(LOTES, json=nuevo).status_code == 400  # sin vínculo aprobado


def test_a1_la_cooperativa_ve_los_datos_del_comprador_y_lo_aprueba(como, usuarios, pendiente, crear_lote, db):
    lista = como("coop").get("/api/v1/vinculos").json()
    assert (lista[0]["estado"], lista[0]["tostador"], lista[0]["proveedor_id"]) == (
        "PENDIENTE",
        "Tostaduría A",
        pendiente.id,
    )
    r = como("coop").post(f"/api/v1/vinculos/{pendiente.id}/aprobar")
    assert r.status_code == 200 and r.json()["estado"] == "VINCULADO"
    lote = crear_lote(coop_id=usuarios["coop"].organizacion_id)
    assert [x["id"] for x in como("a").get(LOTES).json()] == [lote.id]
    assert _comprar(como("a"), lote.id, moneda="PEN").status_code == 201
    assert como("coop").post(f"/api/v1/vinculos/{pendiente.id}/aprobar").status_code == 409  # ya resuelta


def test_a1_rechazar_deja_al_comprador_sin_acceso_y_libera_la_invitacion(como, db, usuarios, pendiente):
    assert como("coop").post(f"/api/v1/vinculos/{pendiente.id}/rechazar").status_code == 204
    db.refresh(pendiente)
    assert pendiente.estado_vinculo == EstadoVinculo.SIN_VINCULAR and pendiente.organizacion_proveedora_id is None
    assert como("coop").get("/api/v1/vinculos").json() == []
    assert como("a").post(f"/api/v1/proveedores/{pendiente.id}/invitaciones").status_code == 201


def test_a1_solo_la_cooperativa_del_vinculo_resuelve(como, db, usuarios, pendiente):
    assert como("a").post(f"/api/v1/vinculos/{pendiente.id}/aprobar").status_code == 403  # un tostador no aprueba
