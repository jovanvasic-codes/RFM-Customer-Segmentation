# RFM Segmentacija kupaca i napredna analitika podataka 📊

Ovaj repozitorijum sadrži kompletan analitički pipeline za granularnu segmentaciju kupaca, razvijen u okviru diplomskog rada na **Fakultetu organizacionih nauka (FON)**. Projekat prevazilazi standardne RFM heuristike i fokusira se na identifikaciju prirodnih segmenata u podacima kroz poređenje 128 različitih modela klasterizacije.

## 🚀 Ključne karakteristike projekta
* **Sveobuhvatno poređenje modela:** Testirano 128 konfiguracija klasterizacije (K-Means vs. Agglomerative) kroz 64 jedinstvene varijacije RFM varijabli.
* **Prilagođene metrike:** Uvedena varijabla "Weighted Revenue" (eksponencijalno vremensko opadanje) kako bi se dala veća težina novijim transakcijama, prateći logiku Recency metrike.
* **Granularna dekonstrukcija:** Uspešna dekonstrukcija standardnog "Champions" segmenta (iz 5x5x5 modela) na 6 nivoa vrednosti, omogućavajući hiper-personalizovano targetiranje.
* **Evaluacija zasnovana na metrikama:** Optimizacija modela izvršena primenom Silhouette koeficijenta i Davies-Bouldin indeksa (DBI).

## 🧪 Metodologija
Eksperiment koristi $4 \times 4 \times 4$ matricu RFM varijacija:
- **Recency:** 4 varijacije (uključujući % aktivnih dana).
- **Frequency:** 4 varijacije (uključujući ritam kupovine).
- **Monetary:** 4 varijacije (uključujući ponderisani prihod).

### Evaluacione metrike
Za matematičku potvrdu kvaliteta klastera korišćeni su:
1. **Silhouette Score ($S$):** Meri koheziju i separaciju klastera.
   $$s(i) = \frac{b(i) - a(i)}{\max\{a(i), b(i)\}}$$
2. **Davies-Bouldin Index ($DBI$):** Minimizuje odnos rasejanja unutar klastera i udaljenosti između njih.

## 📈 Ključni nalazi (Model M53)
Pobednički model, **M53 (K-Means)**, izabran je zbog superiornog DBI skora od **0.77** i jedinstvene sposobnosti da izoluje **"Super-Whale"** segmente — ekstremno vredne korisnike koji se često gube u širim kategorijama.

| Segment | Karakteristika | Poslovna strategija |
| :--- | :--- | :--- |
| **Super-Whales** | Ekstremni prihod i frekvencija | VIP tretman i programi lojalnosti |
| **Consistent Loyalists** | Visok ritam, umeren prihod | Česti podsticaji za angažovanje |
| **At-Risk Champions** | Istorijski vredni, niska ažurnost | Automatske "Win-back" kampanje |

## 🛠️ Tehnologije
* **Jezik:** Python 3.9+
* **Biblioteke:** Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn
* **Okruženje:** Virtualenv

## 📂 Struktura projekta
```text
├── data/           # Sirovi i procesirani RFM setovi podataka
├── notebooks/      # Analiza korak-po-korak (EDA, Klasterizacija, Evaluacija)
├── src/            # Modularne Python skripte za obradu podataka
├── outputs/        # Vizuelizacije, Heatmap matrice i rezultati modela
└── requirements.txt