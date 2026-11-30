"""Correcciones de las entrevistas: ficha técnica del lote (Á1 a Á5), documentos (HU-12, G3) y recepción (G1, G2)."""

import pytest

LOTES = "/api/v1/lotes"
COMPRAS = "/api/v1/compras"


def _lote_json(**extra) -> dict:
    return {
        "codigo": "MC-2026-01", "region": "Cajamarca", "variedad": "Caturra", "proceso": "LAVADO", "cosecha": "2026",
        "cantidad_disponible_kg": 300, "precio_kg": 30, **extra,
    }  # fmt: skip


@pytest.fixture
def con_vinculo(usuarios, vincular):
    return vincular(usuarios["a"].organizacion_id, usuarios["coop"].organizacion_id)


# --- Á1 a Á5 ---------------------------------------------------------------------------------------------------


def test_a1_a5_la_cooperativa_publica_un_lote_con_ficha_tecnica_completa(como, con_vinculo):
    r = como("coop").post(
        LOTES,
        json=_lote_json(
            codigo_proveedor="pe-mc", zona="Jaén", finca="Finca El Mirador", altitud_msnm=1750,
            humedad_pct=10.8, actividad_agua=0.55, densidad=720, densidad_unidad="g/L", puntaje_cata=86.5,
            escala="NANOLOTE",
        ),
    )  # fmt: skip
    assert r.status_code == 201, r.text
    lote = r.json()
    assert lote["codigo_proveedor"] == "PE-MC"  # se normaliza a mayúsculas
    assert (lote["zona"], lote["humedad_pct"], lote["actividad_agua"]) == ("Jaén", 10.8, 0.55)
    assert (lote["densidad"], lote["densidad_unidad"], lote["puntaje_cata"], lote["escala"]) == (
        720,
        "g/L",
        86.5,
        "NANOLOTE",
    )


@pytest.mark.parametrize(
    "extra",
    [
        {"codigo_proveedor": "MC"},  # sin país
        {"humedad_pct": 120},
        {"actividad_agua": 1.5},
        {"puntaje_cata": 101},
        {"densidad": 700},  # sin unidad
        {"proceso": "OTRO"},  # sin descripción
        {"escala": "GIGANTE"},
    ],
)
def test_a1_a5_valores_fuera_de_rango_se_rechazan(como, con_vinculo, extra):
    assert como("coop").post(LOTES, json=_lote_json(**extra)).status_code == 422


def test_a3_procesos_combinados_y_nuevos(como, con_vinculo):
    r = como("coop").post(LOTES, json=_lote_json(proceso="FERM_PROLONGADA"))
    assert r.status_code == 201 and r.json()["proceso"] == "FERM_PROLONGADA"
    r = como("coop").post(
        LOTES, json=_lote_json(codigo="MC-2", proceso="OTRO", proceso_detalle="Lavado con fermentación anaeróbica")
    )
    assert r.status_code == 201 and r.json()["proceso_detalle"] == "Lavado con fermentación anaeróbica"


def test_a3_catalogos_incluyen_gesha_anaerobico_y_fermentacion_prolongada(como):
    c = como("a").get(f"{LOTES}/catalogos").json()
    assert "Gesha" in c["variedades"]
    assert {"ANAEROBICO", "FERM_PROLONGADA", "OTRO"} <= set(c["procesos"])
    assert c["escalas"] == ["NANOLOTE", "LOTE_GRANDE", "LOTE_MASIVO"]


def test_a1_busqueda_por_codigo_del_proveedor(como, con_vinculo):
    como("coop").post(LOTES, json=_lote_json(codigo_proveedor="PE-MC"))
    como("coop").post(LOTES, json=_lote_json(codigo="OTRO-1", codigo_proveedor="PE-AB", finca="Otra"))
    r = como("a").get(LOTES, params={"q": "pe-mc"})
    assert [lote["codigo"] for lote in r.json()] == ["MC-2026-01"]
    assert len(como("a").get(LOTES).json()) == 2


# --- HU-12 y G3: documentos ------------------------------------------------------------------------------------


def _adjuntar(c, lote_id, nombre="ficha.pdf", tipo="FICHA_TECNICA", contenido=b"%PDF-1.4 demo"):
    return c.post(
        f"{LOTES}/{lote_id}/documentos", data={"tipo": tipo}, files={"archivo": (nombre, contenido, "application/pdf")}
    )


def test_hu12_la_cooperativa_adjunta_y_el_tostador_vinculado_descarga(como, con_vinculo):
    lote = como("coop").post(LOTES, json=_lote_json()).json()
    r = _adjuntar(como("coop"), lote["id"])
    assert r.status_code == 201 and r.json()["propio"] is True
    docs = como("a").get(f"{LOTES}/{lote['id']}/documentos").json()
    assert [d["nombre_archivo"] for d in docs] == ["ficha.pdf"] and docs[0]["propio"] is False
    d = como("a").get(f"/api/v1/documentos/{docs[0]['id']}/descarga")
    assert d.status_code == 200 and d.content == b"%PDF-1.4 demo"
    assert "attachment" in d.headers["content-disposition"]


def test_g3_el_tostador_adjunta_hasta_diez_documentos_y_son_privados(como, con_vinculo, usuarios, db, vincular):
    lote = como("coop").post(LOTES, json=_lote_json()).json()
    for i in range(10):
        assert _adjuntar(como("a"), lote["id"], f"guia{i}.pdf", "GUIA_TRANSPORTE").status_code == 201
    assert _adjuntar(como("a"), lote["id"], "guia11.pdf", "GUIA_TRANSPORTE").status_code == 409
    # el proveedor no ve los documentos del tostador
    assert como("coop").get(f"{LOTES}/{lote['id']}/documentos").json() == []
    # otro tostador vinculado tampoco
    vincular(usuarios["b"].organizacion_id, usuarios["coop"].organizacion_id)
    assert como("b").get(f"{LOTES}/{lote['id']}/documentos").json() == []


def test_documentos_validan_formato_tamano_y_acceso(como, con_vinculo):
    lote = como("coop").post(LOTES, json=_lote_json()).json()
    assert _adjuntar(como("coop"), lote["id"], "virus.exe").status_code == 422
    assert _adjuntar(como("coop"), lote["id"], contenido=b"").status_code == 422
    assert _adjuntar(como("coop"), lote["id"], contenido=b"x" * (5 * 1024 * 1024 + 1)).status_code == 413
    assert _adjuntar(como("b"), lote["id"]).status_code == 404  # sin vínculo no ve el lote


def test_solo_quien_adjunto_elimina(como, con_vinculo):
    lote = como("coop").post(LOTES, json=_lote_json()).json()
    doc = _adjuntar(como("coop"), lote["id"]).json()
    assert como("a").delete(f"/api/v1/documentos/{doc['id']}").status_code == 403
    assert como("coop").delete(f"/api/v1/documentos/{doc['id']}").status_code == 204
    assert como("coop").get(f"{LOTES}/{lote['id']}/documentos").json() == []


# --- G1 y G2: recepción ----------------------------------------------------------------------------------------


@pytest.fixture
def compra(como, con_vinculo) -> dict:
    lote = como("coop").post(LOTES, json=_lote_json()).json()
    return como("a").post(
        COMPRAS,
        json={"lote_id": lote["id"], "cantidad_kg": 60, "precio_kg": 30, "fecha_compra": "2026-11-19",
              "fecha_entrega_acordada": "2026-11-29"},
    ).json()  # fmt: skip


def _recibir(c, compra_id, **extra):
    return c.post(
        f"{COMPRAS}/{compra_id}/recepcion", json={"fecha_recepcion": "2026-11-29", "cantidad_recibida_kg": 58, **extra}
    )


def test_g1_sin_precio_final_se_conserva_el_acordado(como, compra):
    rec = _recibir(como("a"), compra["id"]).json()["recepcion"]
    assert (rec["precio_acordado_kg"], rec["precio_final_kg"], rec["variacion_precio_kg"]) == (30, 30, 0)
    assert rec["total_final"] == 58 * 30


def test_g1_variacion_de_precio_exige_motivo_y_conserva_el_valor_original(como, compra):
    assert _recibir(como("a"), compra["id"], precio_final_kg=27).status_code == 422
    r = _recibir(como("a"), compra["id"], precio_final_kg=27, motivo_variacion_precio="Puntaje menor al acordado")
    assert r.status_code == 201
    c = r.json()
    assert c["precio_kg"] == 30  # el precio acordado de la orden no cambia
    rec = c["recepcion"]
    assert (rec["precio_final_kg"], rec["variacion_precio_kg"], rec["motivo_variacion_precio"]) == (
        27,
        -3,
        "Puntaje menor al acordado",
    )
    assert rec["total_final"] == 58 * 27


def test_g2_la_evaluacion_de_calidad_queda_ligada_a_la_recepcion(como, compra):
    r = _recibir(
        como("a"), compra["id"], puntaje_cata=84.25, notas_sabor="Chocolate, naranja", notas_aroma="Floral",
        humedad_pct=10.5, actividad_agua=0.56, resultados_laboratorio="Defectos: 3 primarios",
    )  # fmt: skip
    rec = r.json()["recepcion"]
    assert (rec["puntaje_cata"], rec["notas_sabor"], rec["humedad_pct"]) == (84.25, "Chocolate, naranja", 10.5)
    assert rec["resultados_laboratorio"] == "Defectos: 3 primarios"
    assert _recibir(como("a"), compra["id"], puntaje_cata=120).status_code in (409, 422)
