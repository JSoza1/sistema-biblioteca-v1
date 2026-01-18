# 📚 Sistema de Gestión de Biblioteca (Versión 1)

Este proyecto implementa un sistema básico de gestión de biblioteca a través de una interfaz de línea de comandos (CLI). Es una aplicación introductoria diseñada para demostrar lógica de programación fundamental en Python, utilizando estructuras de datos en memoria.

---

## 📋 Descripción

El sistema permite administrar el inventario de una biblioteca de manera sencilla. Los datos se manejan utilizando **listas paralelas** para almacenar los títulos y sus correspondientes cantidades de ejemplares. 

> ⚠️ **Nota Importante sobre Persistencia:**  
> Esta es una versión inicial que almacena los datos **únicamente en memoria RAM**. 
> Esto significa que **toda la información se perderá al cerrar el programa**. No hay base de datos ni archivos de guardado en esta versión.

---

## 🚀 Características Principales

*   **Menú Interactivo:** Interfaz de consola clara con 9 opciones.
*   **Gestión de Inventario (CRUD Completo):**
    *   **C**reation (Crear): Ingresar nuevos títulos.
    *   **R**ead (Leer): Consultar catálogo completo, disponibilidad por título y lista de agotados.
    *   **U**pdate (Actualizar): Modificar stock mediante ingresos directos, préstamos o devoluciones.
    *   **D**elete (Eliminar): Eliminar títulos del sistema.
*   **Validaciones:** Controles básicos para evitar entradas inválidas (títulos vacíos, números negativos, opciones inexistentes).

---

## 🛠️ Requisitos Técnicos

*   **Python 3.10** o superior (necesario por el uso de la estructura `match case`).

---

## 💻 Instalación y Uso

1.  Clona el repositorio:
    ```bash
    git clone https://github.com/JSoza1/sistema-biblioteca-v1.git
    ```
2.  Navega a la carpeta del proyecto:
    ```bash
    cd sistema-biblioteca-v1
    ```
3.  Ejecuta el programa:
    ```bash
    python main.py
    ```

---

## 🔜 Próximos Pasos (Versión 2)

Para una gestión más avanzada que incluya guardado de datos y una mejor estructura, consulta la **Versión 2** de este sistema: [sistema-biblioteca-v2](https://github.com/JSoza1/sistema-biblioteca-v2).

---

Hecho por **Jsoza**