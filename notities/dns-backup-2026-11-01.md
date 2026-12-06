# DNS-backup vertrouwthuis.nl (1 november 2026, vóór de verhuizing)

Nameservers: ns01.hostnet.nl, ns02.hostnet.nl  (NIET wijzigen)

## Website (dit zijn de enige records die we straks aanpassen)
| Naam                 | Type | Waarde                              |
|----------------------|------|-------------------------------------|
| vertrouwthuis.nl     | A    | 77.111.241.203                      |
| vertrouwthuis.nl     | AAAA | 2a02:2350:5:119:58:549d:8c15:2419   |
| www.vertrouwthuis.nl | A    | 77.111.241.203                      |
| www.vertrouwthuis.nl | AAAA | 2a02:2350:5:119:58:549d:8c15:2419   |
(Bij Hostnet zijn dit "standaard-records", aan/uit te zetten via het uitklapblok bovenaan "DNS wijzigen".)

## Mail (NIET aanraken)
| Naam                              | Type  | Waarde                                       |
|-----------------------------------|-------|----------------------------------------------|
| vertrouwthuis.nl                  | MX    | 10 mx1/mx2/mx3/mx4.mailpod13-cph3.g1i.hostnet.nl |
| www.vertrouwthuis.nl              | MX    | 0 .  (geen mail op www)                      |
| vertrouwthuis.nl                  | TXT   | v=spf1 a mx include:_spf.hostnet.nl -all     |
| _dmarc.vertrouwthuis.nl           | TXT   | v=DMARC1; p=reject                           |
| ed1/ed2/rsa1/rsa2._domainkey      | CNAME | *.dkim.cjpi5mivp.service.one (DKIM)          |
| _autodiscover._tcp                | SRV   | 40 10 443 autodiscover.hostnet.nl            |
| autoconfig                        | CNAME | autodiscover.hostnet.nl                      |
| webmail / www.webmail             | CNAME | ox.hostnet.nl                                |
| autocluster                       | TXT   | 1                                            |
| _acme-challenge                   | TXT   | (Hostnet SSL, standaard-record)              |

## Terugdraaien
Nieuwe A/AAAA-records verwijderen en de standaard A/AAAA-records weer aanzetten.
Hostnet bewaart ook versies ("Versie terugzetten" in het DNS-scherm).

## Let op
SPF bevat "a": na de omzetting wijst "a" naar de nieuwe webhost. Mail uit de Hostnet-mailboxen
valt onder "mx" en "include:_spf.hostnet.nl", dus dat blijft werken. Na omzetten even een
testmail naar een Gmail-adres sturen en controleren dat SPF/DKIM/DMARC op PASS staan.
