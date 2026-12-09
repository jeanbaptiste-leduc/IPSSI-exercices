Requête N°2

SELECT nom
FROM commande_ligne
GROUP BY nom
HAVING COUNT(DISTINCT commande_id) > 1
ORDER BY nom

OUTPUT:
"Produit 00"
"Produit 07"
"Produit 12"
"Produit 2E"
"Produit 3C"
"Produit 52"
"Produit 67"
"Produit 6D"
"Produit 78"
"Produit 8A"
"Produit 93"
"Produit 95"
"Produit C4"
"Produit D6"
"Produit D9"
"Produit DD"
"Produit DE"
"Produit E1"
"Produit FC"

Requête N°3 (not alone):

SELECT nom, STRING_AGG(commande_id::text, ', ' ORDER BY commande_id) AS commandes
FROM commande_ligne
GROUP BY nom
HAVING COUNT(DISTINCT commande_id) > 1
ORDER BY nom

OUTPUT:
"Produit 00" "5, 14"
"Produit 07" "4, 10"
"Produit 12" "12, 18"
"Produit 2E" "16, 46"
"Produit 3C" "31, 36"
"Produit 52" "15, 42"
"Produit 67" "15, 17, 26"
"Produit 6D" "23, 29, 40, 41"
"Produit 78" "2, 4"
"Produit 8A" "23, 41"
"Produit 93" "28, 47"
"Produit 95" "22, 32"
"Produit C4" "20, 46"
"Produit D6" "7, 33"
"Produit D9" "3, 7"
"Produit DD" "20, 25"
"Produit DE" "32, 48"
"Produit E1" "6, 22"
"Produit FC" "10, 21"

Requête 4:

UPDATE commande_ligne
SET prix_total = prix_unitaire \* quantite;

OUTPUT:
UPDATE 120

Query returned successfully in 97 msec.

Requête 5:

SELECT cl.nom, cl.prix_total, c.date_achat, cli.prenom, cli.nom
FROM commande_ligne cl
INNER JOIN commande c ON c.id = cl.commande_id
INNER JOIN client cli ON cli.id = c.client_id
GROUP BY cl.nom, cl.prix_total,c.date_achat, cli.prenom, cli.nom;

OUTPUT:
"Produit 3D" 260.81998 "2019-02-19" "Valentin" "Vespasien"
"Produit 4D" 344.85 "2019-01-19" "Manon" "Durand"
"Produit C3" 77.98 "2019-02-07" "Amaury" "Payet"
"Produit 1A" 343.62 "2019-02-10" "Armel" "Vigneron"
"Produit 20" 114.4 "2019-02-05" "Joachim" "Leon"
"Produit C4" 414.94998 "2019-01-22" "Patrick" "Saunier"
"Produit 1D" 596 "2019-01-19" "Manon" "Durand"
"Produit A1" 632.38 "2019-01-16" "Olivier" "Riou"
"Produit 41" 20.58 "2019-02-02" "Muriel" "Dupuis"
"Produit CE" 907.2 "2019-01-21" "Gustave" "Collin"
"Produit DE" 208.08 "2019-02-19" "Valentin" "Vespasien"
"Produit 21" 61.26 "2019-02-18" "Armel" "Vigneron"
"Produit BE" 177.9 "2019-02-15" "Jacinthe" "Langlois"
"Produit 53" 334.76 "2019-01-03" "Gustave" "Collin"
"Produit D9" 202.65001 "2019-01-10" "Valentin" "Vespasien"
"Produit DB" 182.7 "2019-02-19" "Valentin" "Vespasien"
"Produit 6E" 145.44 "2019-02-18" "Armel" "Vigneron"
"Produit 3A" 510.72 "2019-02-17" "Christiane" "Riou"
"Produit 52" 733.44 "2019-01-17" "Gustave" "Collin"
"Produit D9" 132.37 "2019-01-04" "Muriel" "Dupuis"
"Produit 00" 864.5 "2019-01-08" "Patrick" "Saunier"
"Produit 67" 190.16 "2019-01-19" "Manon" "Durand"
"Produit 07" 54.78 "2019-01-07" "Olivier" "Riou"
"Produit F8" 238.44 "2019-02-18" "Armel" "Vigneron"
"Produit 67" 912.87 "2019-01-17" "Gustave" "Collin"
"Produit 78" 237.59999 "2019-01-07" "Olivier" "Riou"
"Produit 5E" 810.19995 "2019-02-08" "Valentin" "Vespasien"
"Produit 95" 308.63998 "2019-01-25" "Maris" "Buisson"
"Produit 52" 651.44 "2019-02-13" "Emilien" "Camus"
"Produit 62" 505.02 "2019-02-06" "Gustave" "Collin"
"Produit EF" 203.25 "2019-02-16" "Lucas" "Jung"
"Produit E1" 695.24 "2019-01-25" "Maris" "Buisson"
"Produit 24" 223.51001 "2019-02-10" "Armel" "Vigneron"
"Produit 68" 34.96 "2019-01-01" "Arnaude" "Vallee"
"Produit F4" 381.55 "2019-01-23" "Patrick" "Saunier"
"Produit B4" 131 "2019-02-14" "Jacinthe" "Langlois"
"Produit 93" 106.68 "2019-02-18" "Armel" "Vigneron"
"Produit 13" 181.02 "2019-01-20" "Patrick" "Saunier"
"Produit 7F" 750.96 "2019-02-11" "Maurice" "Huet"
"Produit D2" 832.32 "2019-02-04" "Arnaude" "Vallee"
"Produit 07" 488.75 "2019-01-13" "Fabrice" "Foucher"
"Produit FD" 489.68 "2019-02-14" "Jacinthe" "Langlois"
"Produit A9" 59.699997 "2019-02-18" "Armel" "Vigneron"
"Produit 4C" 546.6 "2019-01-20" "Patrick" "Saunier"
"Produit FC" 348 "2019-01-13" "Fabrice" "Foucher"
"Produit A6" 3.8 "2019-01-13" "Fabrice" "Foucher"
"Produit DD" 364.7 "2019-02-01" "Manon" "Durand"
"Produit 6D" 329.4 "2019-02-04" "Arnaude" "Vallee"
"Produit 8A" 775.44006 "2019-01-27" "Emilien" "Camus"
"Produit 09" 387.72998 "2019-01-15" "Manon" "Durand"
"Produit D4" 350.05002 "2019-02-15" "Jacinthe" "Langlois"
"Produit 6F" 15.68 "2019-02-09" "Joachim" "Leon"
"Produit C7" 1129.3 "2019-01-11" "Christiane" "Riou"
"Produit C4" 56.43 "2019-02-17" "Christiane" "Riou"
"Produit 67" 784 "2019-02-02" "Maurice" "Huet"
"Produit 3C" 515.6 "2019-02-05" "Lucas" "Jung"
"Produit 95" 150.88 "2019-02-06" "Gustave" "Collin"
"Produit 60" 236.04001 "2019-02-05" "Lucas" "Jung"
"Produit 92" 324.96 "2019-01-01" "Arnaude" "Vallee"
"Produit 9B" 179.16 "2019-02-15" "Jacinthe" "Langlois"
"Produit 2D" 611.55 "2019-01-25" "Maris" "Buisson"
"Produit 7A" 89.72 "2019-01-08" "Patrick" "Saunier"
"Produit 85" 214.79999 "2019-02-16" "Lucas" "Jung"
"Produit F0" 49.77 "2019-02-16" "Lucas" "Jung"
"Produit 12" 293.52 "2019-01-20" "Patrick" "Saunier"
"Produit 7C" 323.84 "2019-01-07" "Olivier" "Riou"
"Produit B9" 30.71 "2019-01-29" "Christiane" "Riou"
"Produit C5" 467.88 "2019-02-19" "Valentin" "Vespasien"
"Produit E5" 192.16 "2019-01-29" "Christiane" "Riou"
"Produit CB" 226.38 "2019-01-16" "Amaury" "Payet"
"Produit E1" 764.37 "2019-01-09" "Lucas" "Jung"
"Produit 78" 35.94 "2019-01-03" "Gustave" "Collin"
"Produit 2E" 136.4 "2019-01-18" "Maris" "Buisson"
"Produit EE" 98.4 "2019-01-27" "Emilien" "Camus"
"Produit A3" 612.56 "2019-01-07" "Olivier" "Riou"
"Produit 63" 23.66 "2019-02-06" "Gustave" "Collin"
"Produit 2E" 134.3 "2019-02-17" "Christiane" "Riou"
"Produit B2" 93.68 "2019-02-08" "Firmin" "Marais"
"Produit 36" 154.79999 "2019-01-19" "Manon" "Durand"
"Produit 93" 422.73 "2019-02-03" "Muriel" "Dupuis"
"Produit 12" 94.72 "2019-01-15" "Manon" "Durand"
"Produit 4B" 97 "2019-01-14" "Emilien" "Camus"
"Produit 6D" 121.92 "2019-01-27" "Emilien" "Camus"
"Produit 3C" 554.7 "2019-02-09" "Fabrice" "Foucher"
"Produit BB" 861.4 "2019-01-07" "Olivier" "Riou"
"Produit FC" 128.52 "2019-01-23" "Patrick" "Saunier"
"Produit 9A" 93.36 "2019-02-04" "Arnaude" "Vallee"
"Produit 49" 20.56 "2019-01-25" "Maris" "Buisson"
"Produit 2A" 222.62 "2019-01-13" "Fabrice" "Foucher"
"Produit 8A" 445.9 "2019-02-12" "Valentin" "Vespasien"
"Produit 6C" 292.6 "2019-01-25" "Maris" "Buisson"
"Produit DE" 21.400002 "2019-02-06" "Gustave" "Collin"
"Produit DD" 507.84 "2019-01-22" "Patrick" "Saunier"
"Produit D6" 283.94998 "2019-02-07" "Amaury" "Payet"
"Produit C8" 16.12 "2019-01-29" "Christiane" "Riou"
"Produit EA" 225.56 "2019-01-16" "Amaury" "Payet"
"Produit F9" 552.54 "2019-02-17" "Christiane" "Riou"
"Produit 65" 250.92 "2019-02-03" "Muriel" "Dupuis"
"Produit 22" 40.78 "2019-01-20" "Patrick" "Saunier"
"Produit 55" 1000.08 "2019-01-11" "Lucas" "Jung"
"Produit D0" 79.92 "2019-02-07" "Amaury" "Payet"
"Produit 05" 264.12 "2019-02-17" "Christiane" "Riou"
"Produit 00" 590.94 "2019-01-16" "Olivier" "Riou"
"Produit 72" 579 "2019-02-19" "Valentin" "Vespasien"
"Produit 6B" 294.12 "2019-02-12" "Valentin" "Vespasien"
"Produit D6" 100.14 "2019-01-10" "Valentin" "Vespasien"
"Produit 6A" 124.5 "2019-02-16" "Lucas" "Jung"
"Produit DF" 647.1 "2019-02-11" "Maurice" "Huet"
"Produit 19" 148.70999 "2019-01-01" "Arnaude" "Vallee"
"Produit 43" 246.36002 "2019-01-22" "Patrick" "Saunier"
"Produit 6D" 127.12 "2019-02-12" "Valentin" "Vespasien"
"Produit 86" 347.6 "2019-02-15" "Jacinthe" "Langlois"
"Produit 1C" 68.100006 "2019-02-13" "Emilien" "Camus"
"Produit 4A" 267.19998 "2019-02-15" "Jacinthe" "Langlois"
"Produit 0F" 108.12 "2019-02-01" "Manon" "Durand"
"Produit 16" 169.6 "2019-02-09" "Joachim" "Leon"
"Produit E4" 938.7 "2019-02-19" "Valentin" "Vespasien"
"Produit 6D" 562.02 "2019-02-12" "Valentin" "Vespasien"
"Produit BD" 808.85004 "2019-01-10" "Valentin" "Vespasien"
"Produit 54" 342.22998 "2019-02-02" "Muriel" "Dupuis"

Requête 6 (not alone):

UPDATE commande c
SET cache_prix_total = t.total
FROM (SELECT commande_id, SUM(prix_total) AS total
FROM commande_ligne
GROUP BY commande_id) t
WHERE t.commande_id = c.id;

OUTPUT:
UPDATE 48

Query returned successfully in 139 msec.

Requête 7 (not alone):

SELECT DATE_TRUNC('month', date_achat)::date AS mois,
ROUND(SUM(cache_prix_total)::numeric, 2) AS total
FROM commande
GROUP BY 1
ORDER BY 1;

OUTPUT:
"2019-01-01" 21259.60
"2019-02-01" 18616.70

Requête 8:

SELECT cli.nom, c.cache_prix_total
FROM client cli
INNER JOIN commande c ON c.client_id = cli.id
GROUP BY cli.nom, c.cache_prix_total
ORDER BY c.cache_prix_total DESC
LIMIT 10;

OUPUT:
"Vespasien" 2637.1797
"Riou" 2090.18
"Buisson" 1928.5901
"Collin" 1646.31
"Riou" 1518.11
"Huet" 1398.06
"Langlois" 1321.91
"Durand" 1285.81
"Vallee" 1255.08
"Riou" 1223.3201

Requête 9:

SELECT cache_prix_total, date_achat
FROM commande
GROUP BY date_achat, cache_prix_total
ORDER BY date_achat;

OUTPUT:
508.62997 "2019-01-01"
370.7 "2019-01-03"
132.37 "2019-01-04"
2090.18 "2019-01-07"
954.22 "2019-01-08"
764.37 "2019-01-09"
1111.64 "2019-01-10"
1000.08 "2019-01-11"
1129.3 "2019-01-11"
1063.17 "2019-01-13"
97 "2019-01-14"
482.44998 "2019-01-15"
451.94 "2019-01-16"
1223.3201 "2019-01-16"
1646.31 "2019-01-17"
136.4 "2019-01-18"
1285.81 "2019-01-19"
1061.92 "2019-01-20"
907.2 "2019-01-21"
1169.15 "2019-01-22"
510.07 "2019-01-23"
1928.5901 "2019-01-25"
995.7601 "2019-01-27"
238.99 "2019-01-29"
472.82 "2019-02-01"
362.80997 "2019-02-02"
784 "2019-02-02"
673.65 "2019-02-03"
1255.08 "2019-02-04"
114.4 "2019-02-05"
751.64 "2019-02-05"
700.96 "2019-02-06"
441.85 "2019-02-07"
93.68 "2019-02-08"
810.19995 "2019-02-08"
185.28 "2019-02-09"
554.7 "2019-02-09"
567.13 "2019-02-10"
1398.06 "2019-02-11"
573.02 "2019-02-12"
856.14 "2019-02-12"
719.54004 "2019-02-13"
620.68 "2019-02-14"
1321.91 "2019-02-15"
592.32 "2019-02-16"
1518.11 "2019-02-17"
611.52 "2019-02-18"
2637.1797 "2019-02-19"

Requête 10:

ALTER TABLE commande ADD column category integer;

OUTPUT:
ALTER TABLE

Query returned successfully in 123 msec.

Requête 11:

UPDATE commande
SET category = CASE
WHEN cache_prix_total < 200 THEN 1
WHEN cache_prix_total <= 500 THEN 2
WHEN cache_prix_total <= 1000 THEN 3
ELSE 4
END;

OUTPUT:
UPDATE 48

Query returned successfully in 66 msec.

Requête 12:

CREATE TABLE commande_category (
category integer PRIMARY KEY,
descriptif varchar(100) NOT NULL
);

OUPUT:
CREATE TABLE

Query returned successfully in 175 msec.

Requête 13:

INSERT INTO commande_category (category, descriptif) VALUES
(1, 'Moins de 200 €'),
(2, 'Entre 200 € et 500 €'),
(3, 'Entre 500 € et 1 000 €'),
(4, 'Plus de 1 000 €');

OUTPUT:
INSERT 0 4

Query returned successfully in 88 msec.

Requête 14 (not alone):

DELETE FROM commande_ligne
WHERE commande_id IN (SELECT id FROM commande WHERE date_achat < '2019-02-01');

DELETE FROM commande
WHERE date_achat < '2019-02-01';
