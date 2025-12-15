# 📦 Odoo Demo Module — by María Ángeles Alonso

Este repositorio contiene un **módulo de ejemplo para Odoo**, diseñado con fines educativos y como demostración de mis conocimientos en **Administración y Programación de Sistemas ERP-CRM**.

El objetivo de este módulo es mostrar:

- La estructura básica de un módulo Odoo  
- La creación de un **modelo personalizado**  
- La definición de **vistas en XML** (formulario + listado)  
- La creación de **menus, acciones y jerarquía de navegación**  
- Cómo documentar y versionar un proyecto usando **Git y GitHub**

---

## 🧩 Estructura del módulo
my_custom_module/
│
├── init.py
├── manifest.py
│
├── models/
│ ├── init.py
│ └── my_model.py
│
└── views/
└── my_model_view.xml


---

## 🧠 ¿Qué incluye este módulo?

### 🔹 Modelo personalizado (`my.model`)
Campos:
- `name` – Nombre del registro  
- `description` – Texto descriptivo  
- `active` – Booleano para activar/desactivar  

### 🔹 Vistas XML
Incluye:
- Vista formulario  
- Vista lista  
- Acción de ventana  
- Menús y submenús propios  

---

## 🚀 Instalación

1. Clonar el repositorio:
```bash
git clone https://github.com/AngelesAlonso/odoo-demo-module.git
