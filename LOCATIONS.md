# Instagram-locaties

Locatietags voor Instagram-posts (Buffer: metadata.instagram.geolocation {id, text}). Alleen de naam werkt niet: Buffer slaat dan niets op. Gebruik alleen nummers van een bestaande Instagram-locatiepagina (instagram.com/explore/locations/<id>/...), nooit raden. Alleen openbare, algemene plekken; nooit een plek die naar een echte persoon wijst.

| Plek | id | Bron | Status |
|---|---|---|---|
| Utrecht Science Park | 1032956464 | https://www.instagram.com/explore/locations/1032956464/utrecht-science-park/ | Niet werkend 13 dec: Reel gaf Buffer-error op het locatieveld (Buffer meldt een inmiddels opgeloste bug). Weggehaald; pas opnieuw proberen als Oude Gracht op 20 dec wel lukt |
| Oude Gracht, Utrecht | 155799 | https://www.instagram.com/explore/locations/155799/oude-gracht-utrecht/ | Niet werkend 20 dec: Reel 20 dec gaf opnieuw dezelfde Buffer-error op het locatieveld, ook na verwijderen en opnieuw toevoegen. Weggehaald, Reel verplaatst naar 29 dec zonder locatie |
| Station Utrecht Centraal | 1035393262 | https://www.instagram.com/explore/locations/1035393262/utrecht/station-utrecht-centraal/ | Gevonden 9 dec; op 20 dec uit post 24 dec gehaald (locaties staan op pauze, zie onder) |
| Wilhelmina Park, Utrecht | 848425621 | https://www.instagram.com/explore/locations/848425621/netherlands/utrecht/wilhelmina-park-utrecht/ | Gevonden 16 dec; op 20 dec uit post 27 dec gehaald (locaties staan op pauze, zie onder) |
| UMC Utrecht | 331278 | https://www.instagram.com/explore/locations/331278/netherlands/utrecht/umc-utrecht/ | Gevonden, niet gebruikt (ziekenhuis, past niet bij posts) |

Nog niet gevonden: de stad Utrecht zelf, Neude, Domplein (zoekopdrachten 9, 13, 16, 23, 27 en 30 dec leverden geen locatiepagina op). Zoek met WebSearch (allowed_domains instagram.com) naar "explore/locations" + plek en voeg ze hier toe.

**Pauze sinds 20 december 2026:** twee Reels met een locatie (13 en 20 dec) faalden allebei in Buffer op het locatieveld; Reels zonder locatie (8 dec) gingen wel goed. Alle locaties zijn uit ingeplande posts gehaald en nieuwe posts krijgen geen locatie tot Schelte het in Buffer zelf heeft getest of Buffer-support het oplost. Een beeldpost met locatie is nog nooit geprobeerd.
