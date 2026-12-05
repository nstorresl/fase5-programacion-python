# Fase 5 - Evaluación Final POA · Problema 1

**Curso:** Fundamentos de Programación (213022) · UNAD
**Estudiante:** Nicolas Stiven Torres Leon · Grupo 213022A_2204

## Descripción

Programa en Python que clasifica el nivel de compromiso de sesiones de clientes en una plataforma digital.
Los datos se guardan en una matriz donde cada fila es:

```
[ID del cliente, Duración de la sesión (segundos), Número de clics]
```

## Reglas de clasificación

| Clasificación | Condición |
|---|---|
| Alto | Duración > 180 s **y** clics > 8 |
| Bajo | Duración < 60 s **o** clics < 3 |
| Medio | Cualquier otro caso |

## Cómo ejecutarlo

```
python Problema_01_NicolasTorres.py
```

## Salida esperada

```
ID Cliente    Duración   Clics   Compromiso
C001             240 s      12   Alto
C002              45 s      10   Bajo
C003             120 s       5   Medio
C004             200 s       2   Bajo
C005             300 s       9   Alto
C006              90 s       4   Medio
```
