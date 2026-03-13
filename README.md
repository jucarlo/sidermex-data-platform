# SiderMex Data Platform

Plataforma de ingeniería de datos e inteligencia artificial para el sistema
de control de inventarios de SiderMex — empresa productora de acero de
alta dureza en México.

---

## Descripción del Proyecto

Este repositorio contiene los pipelines de datos, modelos analíticos,
dashboards y modelos de Machine Learning desarrollados para mejorar la
toma de decisiones en la gestión de inventarios de materias primas
(chatarra, hierro esponja, ferroaleaciones).

---

## Estructura de Carpetas
```
sidermex-data-platform/
│
├── data/                        # Datos del proyecto
│   ├── raw/                     # Datos originales sin modificar
│   ├── staging/                 # Datos en proceso de limpieza
│   └── processed/               # Datos limpios y transformados
│
├── notebooks/                   # Jupyter Notebooks de análisis
│   ├── exploracion/             # Notebooks de exploración inicial
│   ├── transformacion/          # Notebooks de limpieza y transformación
│   └── modelos/                 # Notebooks de Machine Learning
│
├── scripts/                     # Scripts Python de producción
│   ├── extract/                 # Scripts de extracción de datos
│   ├── transform/               # Scripts de transformación
│   ├── load/                    # Scripts de carga a base de datos
│   └── utils/                   # Funciones reutilizables
│           └── data_utils.py    # Utilidades de limpieza y validación
│
├── dbt/                         # Proyecto dbt — modelos SQL analíticos
│   ├── models/
│   │   ├── staging/             # Modelos de staging (capa intermedia)
│   │   └── marts/               # Modelos finales (Star Schema)
│   └── tests/                   # Tests de calidad de datos dbt
│
├── dags/                        # DAGs de Apache Airflow
│
├── ml/                          # Modelos de Machine Learning
│   ├── features/                # Scripts de feature engineering
│   ├── training/                # Scripts de entrenamiento
│   └── inference/               # Scripts de inferencia batch
│
├── docs/                        # Documentación del proyecto
│   ├── arquitectura/            # Diagramas de arquitectura
│   ├── modelo_datos/            # Diagramas del modelo dimensional
│   └── runbooks/                # Guías de operación
│
├── environment.yml              # Entorno Anaconda reproducible
├── .gitignore                   # Archivos excluidos de Git
└── README.md                    # Este archivo
```

---

## Requisitos del Entorno

| Herramienta | Versión | Uso |
|---|---|---|
| Python | 3.11 | Lenguaje principal |
| Anaconda | Latest | Gestión del entorno |
| PostgreSQL | 15 (Docker) | Base de datos analítica |
| Docker Desktop | Latest | Contenerización |
| VS Code | Latest | IDE principal |
| Git | Latest | Control de versiones |

---

## Instalación del Entorno

### 1. Clonar el repositorio
```bash
git clone https://github.com/tu-usuario/sidermex-data-platform.git
cd sidermex-data-platform
```

### 2. Crear el entorno Anaconda
```bash
conda env create -f environment.yml
conda activate dataeng
```

### 3. Levantar PostgreSQL con Docker
```bash
docker run --name pg-data -e POSTGRES_USER=dataeng -e POSTGRES_PASSWORD=dataeng123 -e POSTGRES_DB=inventarios -p 5432:5432 -v pg_data_vol:/var/lib/postgresql/data -d postgres:15
```

### 4. Verificar la instalación
```bash
python -c "import pandas, numpy, sqlalchemy, psycopg2, sklearn, pyspark; print('Entorno OK')"
```

---

## Comandos Clave del Día a Día

### Entorno Anaconda
```bash
# Activar el entorno
conda activate dataeng

# Desactivar el entorno
conda deactivate

# Ver librerías instaladas
conda list

# Actualizar environment.yml después de instalar nuevas librerías
conda env export > environment.yml
```

### Docker — PostgreSQL
```bash
# Iniciar el contenedor (al comenzar a trabajar)
docker start pg-data

# Detener el contenedor (al terminar de trabajar)
docker stop pg-data

# Ver contenedores activos
docker ps

# Ver logs del contenedor
docker logs pg-data

# Conectarse a PostgreSQL desde terminal
docker exec -it pg-data psql -U dataeng -d inventarios
```

### Git — Control de versiones
```bash
# Ver estado del repositorio
git status

# Agregar cambios
git add .

# Hacer commit
git commit -m "descripcion del cambio"

# Subir cambios a GitHub
git push origin main

# Bajar cambios del equipo
git pull origin main
```

### Jupyter Notebook
```bash
# Iniciar Jupyter desde la carpeta del proyecto
jupyter notebook

# O iniciar Jupyter Lab (interfaz más moderna)
jupyter lab
```

---

## Conexión a la Base de Datos
```python
from sqlalchemy import create_engine

engine = create_engine(
    "postgresql+psycopg2://dataeng:dataeng123@localhost:5432/inventarios"
)
```

---

## Equipo

| Nombre | Rol |
|---|---|
| Por definir | Data Engineer |
| Por definir | Data Engineer |

---

## Estado del Proyecto

| Tarea | Estado |
|---|---|
| Tarea 1 — Configuración del entorno | ✅ Completada |
| Tarea 2 — Python para ingeniería de datos | 🔲 Pendiente |
| Tarea 3 — Modelado de datos | 🔲 Pendiente |
| Tarea 4 — Pipelines ETL/ELT | 🔲 Pendiente |
| Tarea 5 — Orquestación con Airflow | 🔲 Pendiente |
| Tarea 6 — PySpark | 🔲 Pendiente |
| Tarea 7 — Dashboards | 🔲 Pendiente |
| Tarea 8 — Calidad de datos | 🔲 Pendiente |
| Tarea 9 — Machine Learning | 🔲 Pendiente |
| Tarea 10 — MLOps y despliegue | 🔲 Pendiente |