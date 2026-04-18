# Mystale Catalog Challenge

Sistema web interno desarrollado con Django para catalogar criaturas energéticas, inspirado en una experiencia visual tipo Pokédex. Permite registrar, consultar, filtrar, editar y eliminar criaturas desde una interfaz web server-side.

## Características

- Catálogo navegable de criaturas energéticas
- Filtro por elemento
- Filtro por nivel de amenaza
- Registro de nuevas criaturas desde interfaz web
- Vista de detalle por criatura
- Edición de criaturas existentes
- Eliminación con confirmación
- Seed de datos demo para poblar el catálogo
- Tests básicos de modelo, formulario y vistas

## Stack técnico

- Python
- Django
- SQLite
- Django Templates
- CSS propio

## Decisiones técnicas importantes

### 1. Una sola app de dominio
Se utilizó una única app llamada `creatures` porque el challenge es acotado y gira en torno a una sola entidad principal. Esto mantiene la estructura simple, clara y fácil de revisar.

### 2. Elementos con `TextChoices`
Las categorías elementales del brief son cerradas y conocidas (`fire`, `water`, `earth`, `lightning`, `shadow`, `crystal`, `wind`, `ice`). Por eso se modelaron con `TextChoices` en vez de una tabla aparte.

### 3. Nivel de amenaza calculado automáticamente
El `threat_level` no se ingresa manualmente. Se calcula automáticamente en backend a partir del promedio simple de las 6 estadísticas de combate:

- `hp`
- `attack`
- `defense`
- `speed`
- `special_attack`
- `special_defense`

Rangos utilizados:

- `D`: 1–24
- `C`: 25–44
- `B`: 45–64
- `A`: 65–84
- `S`: 85–100

Esto evita inconsistencias entre estadísticas y nivel de amenaza.

### 4. `threat_level` persistido pero no editable
Aunque el nivel de amenaza es derivado, se decidió guardarlo en base de datos para facilitar el ordenamiento y el filtrado del catálogo. Sin embargo, siempre se recalcula automáticamente al guardar.

### 5. Historial de migraciones en dos pasos reales
El esquema evolucionó en dos migraciones separadas:

- `0001_initial`: crea la base de `Creature`
- `0002_*`: agrega estadísticas de combate y nivel de amenaza

Esto deja un historial más coherente y defendible que crear dos migraciones artificiales solo para cumplir la pauta.

## Modelo principal

La entidad principal es `Creature`.

Campos principales:

- `name` (único)
- `element`
- `field_description`
- `threat_level`
- `hp`
- `attack`
- `defense`
- `speed`
- `special_attack`
- `special_defense`

## Estructura del proyecto

```text
Mystale/
├── config/
├── creatures/
│   ├── management/
│   │   └── commands/
│   │       └── seed_creatures.py
│   ├── migrations/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── static/
│   └── css/
│       └── styles.css
├── templates/
│   ├── components/
│   └── creatures/
├── .env.example
├── manage.py
└── requirements.txt
```

## Instalación y ejecución local

### 1. Clonar el repositorio

```bash
git clone https://github.com/raulantonino/mystale-catalog-challenge.git
cd mystale-catalog-challenge
```

### 2. Crear y activar entorno virtual

En Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno

Crear un archivo `.env` en la raíz del proyecto usando como referencia `.env.example`.

Contenido esperado:

```env
SECRET_KEY=tu_secret_key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
```

### 5. Aplicar migraciones

```bash
python manage.py migrate
```

### 6. Poblar con datos demo (opcional, recomendado)

```bash
python manage.py seed_creatures --reset
```

### 7. Ejecutar el servidor

```bash
python manage.py runserver
```

Abrir en navegador:

```text
http://127.0.0.1:8000/
```

## Crear superusuario (opcional)

```bash
python manage.py createsuperuser
```

Admin disponible en:

```text
http://127.0.0.1:8000/admin/
```

## Seed de datos

El proyecto incluye un comando de seed para generar un catálogo demo variado.

Cargar o actualizar datos demo:

```bash
python manage.py seed_creatures
```

Reiniciar y volver a cargar:

```bash
python manage.py seed_creatures --reset
```

La seed crea 40 criaturas distribuidas entre los 8 elementos y los 5 niveles de amenaza.

## Ejecutar tests

Todos los tests:

```bash
python manage.py test
```

Solo la app principal:

```bash
python manage.py test creatures
```

## Funcionalidades principales

- Ver catálogo completo
- Filtrar por elemento
- Filtrar por nivel de amenaza
- Ver detalle de criatura
- Crear criatura
- Editar criatura
- Eliminar criatura

## Notas sobre interfaz

La interfaz se trabajó como una Pokédex retro con enfoque técnico:

- lectura rápida de datos
- acentos visuales por elemento
- tarjetas de criatura con estadísticas visibles
- estética inspirada en paneles técnicos de inicios de los 2000

## Posibles mejoras futuras

- paginación del catálogo
- búsqueda por nombre
- más validaciones semánticas del formulario
- cobertura de tests más amplia
- dashboard con métricas por elemento o amenaza
- soporte para imágenes por criatura

## Entregable

Este proyecto fue desarrollado como solución para un technical challenge backend con Django, priorizando:

- claridad técnica
- migraciones coherentes
- modelado de datos consistente
- CRUD completo y funcional
- interfaz legible y con identidad visual
