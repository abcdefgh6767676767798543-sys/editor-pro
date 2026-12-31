# Regras para qualquer IA neste projeto (Claude, OpenCode, Codex etc.)

Projeto: Editor Pro, editor de vídeo Android em Kotlin. A pessoa usa só celular e não programa.
Compilar: `gradle assembleDebug` (Java 17, Gradle 8.10.2). Código em `app/src/main/`.
`projeto.zip` é apenas a cópia original de segurança: não editar nem apagar. O código válido são as pastas.

## Ao começar
1. Ler `HANDOFF.md`.
2. Procurar trabalho da reserva ainda não incorporado: `git fetch origin '+refs/heads/reserva/*:refs/remotes/origin/reserva/*'`.
   Se houver, ler `RELATORIO_RESERVA.md` na branch, revisar o diff e incorporar com `git merge`.
   Para recusar: `git merge -s ours <branch>`. Sem isso a reserva fica travada.
3. Continuar de onde parou. Não recomeçar nem reescrever o que funciona.

## Claude (IA principal)
- Ao iniciar uma tarefa: `estado: claude`, hora atual UTC em `atualizado`, commit e push na `main`.
- A cada etapa concluída: atualizar o relatório e `atualizado`, commit e push.
- Tarefa terminada ou esperando a pessoa: `estado: livre`.
- Para passar a tarefa na hora: `estado: passar`.

## IA reserva
- Trabalha só na tarefa do `HANDOFF.md`. Não editar `.github/`. Não enviar para a `main`.
- Ao terminar: atualizar o relatório no `HANDOFF.md`, dizendo o que foi testado de verdade, e pôr `estado: livre`.
Não faça git commit nem git push; apenas edite os arquivos.
