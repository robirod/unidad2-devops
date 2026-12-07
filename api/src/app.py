import os
from datetime import datetime, timezone
from flask import Flask, jsonify, request

app = Flask(__name__)

APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
UNIDAD_ADMINISTRATIVA = os.getenv(
    "UNIDAD_ADMINISTRATIVA", "Unidad Administrativa Central"
)

# Catálogo simulado autocontenido (fuente única centralizada de documentos)
CATALOGO_DOCUMENTOS = [
    {
        "id": 1,
        "codigo": "DOC-ADM-001",
        "titulo": "Manual de Procedimientos de Atención Ciudadana",
        "categoria": "Manuales",
        "version": "v2.4",
        "fecha_actualizacion": "2026-11-10",
        "responsable": "Coordinación Operativa",
        "estado": "Vigente",
    },
    {
        "id": 2,
        "codigo": "DOC-NOR-014",
        "titulo": "Protocolo de Respaldo y Trazabilidad Documental",
        "categoria": "Normativa",
        "version": "v1.3",
        "fecha_actualizacion": "2026-11-18",
        "responsable": "Oficina de Calidad y Procesos",
        "estado": "Vigente",
    },
    {
        "id": 3,
        "codigo": "DOC-FOR-008",
        "titulo": "Formulario Único de Solicitud de Certificados Internos",
        "categoria": "Formularios",
        "version": "v3.0",
        "fecha_actualizacion": "2026-11-25",
        "responsable": "Departamento de Gestión Administrativa",
        "estado": "Vigente",
    },
    {
        "id": 4,
        "codigo": "DOC-INS-021",
        "titulo": "Instructivo de Control de Acceso y Seguridad de la Información",
        "categoria": "Instructivos",
        "version": "v1.1",
        "fecha_actualizacion": "2026-12-01",
        "responsable": "Seguridad Operacional",
        "estado": "Vigente",
    },
    {
        "id": 5,
        "codigo": "DOC-NOR-019",
        "titulo": "Política de Continuidad Operativa y Gestión de Cambios",
        "categoria": "Normativa",
        "version": "v2.0",
        "fecha_actualizacion": "2026-12-03",
        "responsable": "Subdirección Administrativa",
        "estado": "Vigente",
    },
]


@app.route("/health", methods=["GET"])
def health_check():
    """Endpoint de verificación operativa para Docker Compose y pruebas CI/CD."""
    return (
        jsonify(
            {
                "status": "UP",
                "service": "catalogo-api",
                "version": APP_VERSION,
                "unidad": UNIDAD_ADMINISTRATIVA,
                "timestamp": datetime.now(timezone.utc).isoformat(),
            }
        ),
        200,
    )


@app.route("/api/documentos", methods=["GET"])
def listar_documentos():
    """Entrega el catálogo centralizado de documentos con filtros opcionales."""
    categoria = request.args.get("categoria", "").strip().lower()
    consulta = request.args.get("q", "").strip().lower()

    resultados = CATALOGO_DOCUMENTOS

    if categoria and categoria != "todas":
        resultados = [
            doc for doc in resultados if doc["categoria"].lower() == categoria
        ]

    if consulta:
        resultados = [
            doc
            for doc in resultados
            if consulta in doc["titulo"].lower()
            or consulta in doc["codigo"].lower()
            or consulta in doc["responsable"].lower()
        ]

    return (
        jsonify(
            {
                "unidad": UNIDAD_ADMINISTRATIVA,
                "version_api": APP_VERSION,
                "total": len(resultados),
                "documentos": resultados,
            }
        ),
        200,
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)