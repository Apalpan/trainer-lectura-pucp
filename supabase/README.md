# Backend de TrainerLectura

Supabase es la fuente de verdad para la cuenta, sesiones, intentos, progreso adaptativo, recomendaciones, eventos de Aecodito y biblioteca de fuentes. `localStorage` se conserva como caché offline y para importar el historial anterior una sola vez.

## Seguridad

- Todas las tablas `public.tl_*` tienen RLS por `auth.uid()`.
- La cuenta usa Supabase Auth; el navegador nunca contiene la contraseña.
- El cliente solo incluye la URL y la publishable key pública.
- `OPENAI_API_KEY` se configura únicamente como secret de Edge Functions.
- Las fuentes `.md` se guardan en el bucket privado `trainer-source-md`.
- Los ejercicios generados son borradores `needs_review`; nunca entran al banco público de forma automática.

## Componentes

- Migración: `migrations/20260909072936_create_trainer_lectura_backend.sql`.
- Tutor: `functions/trainer-coach/index.ts`.
- Ingesta: `functions/trainer-ingest-md/index.ts`.
- Contrato de muestra: `../samples/source-template.md`.

## Activar IA generativa

La plataforma funciona sin una API key mediante recomendaciones deterministas. Para activar respuestas generativas y cinco borradores por carga:

```powershell
npx supabase@latest secrets set OPENAI_API_KEY="<valor>" --project-ref ldcczlrarmmvreokpbdq
npx supabase@latest secrets set OPENAI_MODEL="gpt-5-mini" --project-ref ldcczlrarmmvreokpbdq
```

No se debe poner la clave en la UI, GitHub Pages, archivos `.env` versionados ni `localStorage`.

## Despliegue

```powershell
npx supabase@latest functions deploy trainer-coach trainer-ingest-md --project-ref ldcczlrarmmvreokpbdq --use-api
```

La migración se administra mediante el historial de migraciones del proyecto. Antes de cambios posteriores, ejecutar los asesores de seguridad y rendimiento de Supabase.
