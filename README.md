# Taller Interoperabilidad: Adaptador de Interfaz

**Autores:** Marlon Delgado y Edwar Fonseca  
**Asignatura:** Ingeniería de Software II

---

## Objetivo
Implementar una estrategia de interoperabilidad mediante la táctica de Adaptador, garantizando el desacoplamiento estructural, la estabilidad del contrato interno y la resistencia ante cambios externos.

---

## Diagrama de Arquitectura
El sistema principal se aísla por completo del proveedor externo mediante un contrato estable (`ServicioPago`) y adaptadores específicos.

![Diagrama de Arquitectura](diagrama_arquitectura.png)

---

##  Estructura del Proyecto
* `dominio.py`: Define la interfaz interna que representa el contrato estable.
* `sistema.py`: Sistema principal que crea órdenes y procesa pagos sin depender de la estructura del proveedor.
* `adaptador.py` / `adaptador_paypal.py`: Traducen los parámetros internos al formato externo y la respuesta externa al interno.
* `proveedor_externo.py` / `proveedor_paypal.py`: Simulan las APIs inestables de los proveedores.
* `main.py`: Archivo principal para ejecutar el flujo.
* `test_integracion.py`: Prueba automatizada para validar la integración.

---

## Como Ejecutar
Para iniciar el sistema principal y procesar pagos demostrando la interoperabilidad con los múltiples proveedores, ejecuta en la terminal:

`python main.py`

**Resultado de la ejecución:**
![Evidencia de Ejecución](evidencia_main.png)

---

## Evidencia de Pruebas
Se implementó una prueba automatizada para verificar que el sistema principal continúe funcionando cuando el proveedor cambie, aislando la comunicación a través del adaptador. 

Para correr la prueba, ejecuta:

`python -m unittest test_integracion.py`

**Resultado de la prueba automatizada:**
![Evidencia de Pruebas](evidencia_test.png)

