## Cosa fa questa PR
<!-- Una o due frasi. Collegate la issue: "Chiude #12" -->

## Area
- [ ] 1 – account e profili
- [ ] 2 – annunci
- [ ] 3 – ricerca, home, PWA
- [ ] 4 – chat e notifiche
- [ ] infrastruttura / condiviso

## Come provarla
<!-- Passi per chi fa la review: quale pagina aprire, quale endpoint chiamare... -->

## Checklist
- [ ] Ho fatto rebase su `main` prima di aprire la PR
- [ ] I test passano (`pytest`) e il front-end compila (`npm run build`)
- [ ] Se ho cambiato un'API ho aggiornato `docs/api-contratti.md`
- [ ] Se ho aggiunto migrazioni, le ho rigenerate dopo l'ultimo rebase
- [ ] Ho usato i nomi del glossario (`docs/glossario.md`)
- [ ] Niente segreti, password o file `.env` nel commit
