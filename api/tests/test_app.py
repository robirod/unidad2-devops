"""Pruebas automatizadas para los endpoints /health y /api/documentos."""

import os
import sys

# Permite importar app desde api/src/ sin instalar el paquete
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

from app import app  # noqa: E402


def test_health_endpoint():
    """Verifica que /health responda HTTP 200 y estado healthy."""
    client = app.test_client()
    response = client.get("/health")
    data = response.get_json()

    assert response.status_code == 200
    assert data["status"] == "healthy"
    assert "version" in data
    assert "timestamp" in data


def test_documentos_endpoint():
    """Verifica que /api/documentos devuelva el catalogo simulado completo."""
    client = app.test_client()
    response = client.get("/api/documentos")
    data = response.get_json()

    assert response.status_code == 200
    assert data["total"] >= 1
    assert isinstance(data["categorias"], list)
    assert isinstance(data["documentos"], list)

    primer_doc = data["documentos"][0]
    for campo in ("codigo", "titulo", "categoria", "version", "estado"):
        assert campo in primer_doc


def test_documentos_filtro_categoria():
    """Verifica el filtrado de documentos por categoria."""
    client = app.test_client()
    response = client.get("/api/documentos?categoria=Manuales")
    data = response.get_json()

    assert response.status_code == 200
    assert data["total"] >= 1
    assert all(doc["categoria"] == "Manuales" for doc in data["documentos"])
