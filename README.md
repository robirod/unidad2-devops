# Proyecto DevOps Unidad 2 - Catalogo Centralizado de Documentos

Solucion DevOps local compuesta por un servicio `frontend` (`nginx:alpine`) y una `api` (`Python Flask`), orquestados mediante Docker Compose y automatizados con GitHub Actions.

## Arquitectura y flujo de comunicacion

```text
Navegador (http://localhost:8080)
   │
   ▼  Puerto 8080:80
frontend (Nginx Alpine)
   │
   ▼  Red interna Docker (http://api:5000)
api (Python Flask - puerto interno 5000, sin exposicion al host)
```

- `frontend`: sirve la interfaz web del catalogo y actua como proxy inverso para `/api/` y `/health` hacia el nombre de servicio `api`.
- `api`: expone `/health` y `/api/documentos` unicamente dentro de la red `devops_net`.

## Requisitos previos

- Git
- Docker Desktop con Docker Compose habilitado

## Instalacion y ejecucion local

1. Clonar el repositorio y entrar a la carpeta del proyecto:
   ```bash
   git clone https://github.com/robirod/unidad2-devops.git
   cd unidad2-devops
   ```
2. Crear el archivo de variables de entorno local a partir de la plantilla de ejemplo:
   ```bash
   cp .env.example .env
   ```
3. Validar la configuracion declarativa de Docker Compose:
   ```bash
   docker compose config
   ```
4. Construir e iniciar los contenedores en segundo plano:
   ```bash
   docker compose up -d --build
   ```
5. Verificar el estado y healthchecks de los contenedores:
   ```bash
   docker compose ps
   ```
6. Abrir en el navegador: `http://localhost:8080`

## Pruebas y verificacion

- Probar endpoints a traves del proxy Nginx:
  ```bash
  curl http://localhost:8080/health
  curl http://localhost:8080/api/documentos
  ```
- Revisar logs de ambos servicios:
  ```bash
  docker compose logs -f
  ```
- Detener el entorno de manera ordenada:
  ```bash
  docker compose down
  ```

## Seguridad y gestion de secretos

- El archivo `.env.example` contiene unicamente valores ficticios de referencia.
- El archivo `.gitignore` excluye explicitamente `.env` para evitar subir credenciales o configuraciones locales sensibles al repositorio GitHub.
