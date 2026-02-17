# Manager3D

**Manager3D** es una aplicación integral para la gestión de granjas de impresión 3D y proyectos de fabricación aditiva. Diseñada para entusiastas y pequeñas empresas, permite controlar el ciclo de vida completo: desde el inventario de filamentos hasta la entrega del proyecto final, pasando por el cálculo de costes de energía, amortización de máquinas y servicios de post-procesado.

La aplicación destaca por su arquitectura robusta (**Hexagonal**), su capacidad de procesamiento asíncrono y la integración de **Inteligencia Artificial** para la asistencia en cotizaciones.

---

## 🚀 Stack Tecnológico

### Backend & Core
* **Lenguaje:** Python 3.11+
* **Framework Web:** FastAPI
* **Arquitectura:** Hexagonal (Ports and Adapters)
* **AI Framework:** LangChain (Asistente de cotización inteligente)

### Datos & Mensajería
* **Persistencia Principal:** PostgreSQL (Relacional: Proyectos, Inventario, Usuarios)
* **Caché & Estado Tiempo Real:** Redis (Estado en vivo de impresoras, Dashboard)
* **Message Broker:** RabbitMQ (Procesamiento asíncrono de G-codes y cálculos de costes pesados)

### Frontend
* **Framework:** React.js
* **Estilo:** Dashboard de gestión administrativa.

### DevOps & Infraestructura
* **Contenedorización:** Docker & Docker Compose
* **CI/CD:** Jenkins (Pipeline automatizado de test, build y deploy)

---

## 🏛️ Arquitectura del Sistema

El proyecto sigue una **Arquitectura Hexagonal**, asegurando que la lógica de dominio permanezca desacoplada de los frameworks externos, bases de datos o interfaces de usuario.

### Estructura del Proyecto
```text
manager3d/
├── src/
│   ├── domain/              # Lógica de Negocio Pura (Modelos: Printer, Material, Project)
│   ├── application/         # Casos de Uso (Services) y Puertos (Interfaces)
│   ├── infrastructure/      # Adaptadores (Implementaciones reales)
│   │   ├── api/             # FastAPI Routers & Controllers
│   │   ├── database/        # Repositorios PostgreSQL (SQLAlchemy)
│   │   ├── messaging/       # Productores/Consumidores RabbitMQ
│   │   ├── cache/           # Cliente Redis
│   │   └── ai_agent/        # Integración LangChain (LLM)
│   └── main.py              # Entrypoint de la aplicación
├── web/                     # Frontend React
├── docker/                  # Dockerfiles y configuraciones
├── jenkins/                 # Jenkinsfile y scripts CI/CD
└── docker-compose.yml       # Orquestación local