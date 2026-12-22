# Dengue: entrenamiento clínico

Plataforma digital para el entrenamiento en el manejo de pacientes con dengue. Es una PWA instalable que funciona sin conexión.

**Uso exclusivamente educativo, con casos ficticios.** No sustituye el juicio clínico ni debe usarse con pacientes reales. Basada en la NTS N.º 211-MINSA/DGIESP-2024 (Perú). No es una publicación oficial del MINSA.

## Contenido

- **Triaje:** PAM con semáforo, presión de pulso, temperatura, dosis de paracetamol (anexo 20), anexos 12, 18 y 19, y tablas 04 a 10.
- **Simulador:** evolución por pasos, con modo examen.
- **Pacientes:** perfiles ficticios guardados solo en el navegador de cada persona.

## Publicar una versión nueva

1. Editar `src/app.html`.
2. Ejecutar `python3 scripts/build.py`, que regenera `docs/`.
3. Subir los cambios a `main`. GitHub Pages sirve `docs/` y las apps instaladas se actualizan solas.

Desarrollado por *J&G HealthTech Labs* con inteligencia artificial de Anthropic (Claude).
