APE – Semana 3: Gestión de Mascotas

Estudiante: Mayerli Jamilet Torres Nicola

Descripción del proyecto

En esta actividad se desarrollaron dos programas en Python para gestionar la información básica de una mascota, aplicando dos enfoques diferentes: la Programación Tradicional y la Programación Orientada a Objetos (POO).

1. Programación Tradicional

Este programa utiliza variables y funciones para registrar y mostrar la información de una mascota. Solicita mediante el teclado su nombre, especie y edad, y posteriormente presenta los datos ingresados de forma organizada. Para realizar estas tareas se utilizan las funciones registrar_mascota() y mostrar_mascota().

2. Programación Orientada a Objetos (POO)
   
Este programa utiliza una clase llamada Mascota, definida en el archivo mascota.py, que contiene los atributos nombre, especie y edad, además de los métodos mostrar_informacion() y hacer_sonido(). En el archivo main.py se crean dos objetos, Nieve y Kai, para mostrar sus características y ejecutar las acciones correspondientes.


## Organización de los archivos

El proyecto está organizado de la siguiente manera:

```text
APE-Semana-3-Gestion-de-Mascotas/
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

Reflexión

En esta actividad aprendí que la Programación Tradicional y la Programación Orientada a Objetos permiten crear programas para resolver un mismo problema, pero tienen diferentes formas de organizar el código. En la Programación Tradicional se utilizan variables para guardar los datos y funciones para realizar las tareas; en cambio, en la POO se utilizan clases y objetos que reúnen la información y las acciones de cada mascota.

Al comparar los dos programas pude identificar sus diferencias: en el primero, los datos de la mascota se ingresan por teclado y se procesan mediante funciones; en el segundo, se crea una clase llamada Mascota, que permite definir sus características y acciones, y luego crear varios objetos a partir de ella. Comprendí que la Programación Tradicional es más sencilla para programas pequeños, mientras que la POO permite mantener el código más organizado y facilita agregar nuevas mascotas sin repetir toda la estructura del programa. Con esta actividad comprendí que ambos tipos de programación permiten resolver problemas, pero la POO facilita organizar la información y ampliar el programa cuando se necesita agregar nuevas mascotas.
