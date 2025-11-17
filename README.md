# Progetto: Django Blog con Bootstrap

Questo progetto è stato sviluppato come **progetto finale con Python** per dimostrare la capacità di creare un'applicazione web completa utilizzando il framework **Django** e il frontend **Bootstrap**.

## Caratteristiche Principali

*   **Blog Funzionale:** Implementazione di un sistema di blog completo con visualizzazione degli articoli, dettagli e navigazione.
*   **Design Responsive:** Utilizzo del framework Bootstrap per garantire un'interfaccia utente moderna e completamente responsive su tutti i dispositivi.
*   **Area Amministrativa:** Accesso all'interfaccia di amministrazione di Django per la gestione dei contenuti (articoli, utenti, ecc.).

## Anteprima del Progetto

Di seguito sono riportati alcuni screenshot che mostrano l'interfaccia dell'applicazione:

### Pagina Principale del Blog

![Anteprima Pagina Principale](https://files.manuscdn.com/user_upload_by_module/session_file/310419663032728012/xdqccpPtwfzYsMMr.png)

### Dettaglio Articolo

![Anteprima Dettaglio Articolo](https://files.manuscdn.com/user_upload_by_module/session_file/310419663032728012/TWxtVXFUvhmckdRt.png)

### Interfaccia di Amministrazione (Admin)

![Anteprima Interfaccia Admin](https://files.manuscdn.com/user_upload_by_module/session_file/310419663032728012/ZQwReBIuliTuRISI.png)

## Istruzioni per l'Avvio

Per avviare il progetto in locale, segui i seguenti passaggi:

1.  **Clona il repository:**
    ```bash
    git clone <URL_DEL_TUO_REPOSITORY>
    cd django-blog-bootstrap
    ```

2.  **Configura l'ambiente virtuale e installa le dipendenze:**
    *Nota: Il progetto sembra includere un ambiente virtuale pre-compilato (`mydjango/Lib/`). Se non funziona, si consiglia di creare un nuovo ambiente virtuale e installare le dipendenze da un eventuale `requirements.txt`.*

3.  **Esegui le migrazioni del database:**
    ```bash
    python manage.py migrate
    ```

4.  **Avvia il server di sviluppo:**
    ```bash
    python manage.py runserver
    ```
    L'applicazione sarà disponibile all'indirizzo: `http://127.0.0.1:8000/`

## Accesso all'Area Amministrativa

L'interfaccia di amministrazione di Django è accessibile tramite il percorso `/admin`.

1.  **Crea un superutente** (se non ne hai già uno):
    ```bash
    python manage.py createsuperuser
    ```
    Segui le istruzioni a schermo per impostare username e password.

2.  **Accedi all'admin:**
    Apri il tuo browser e naviga all'indirizzo:
    ```
    http://127.0.0.1:8000/admin/
    ```
    Inserisci le credenziali del superutente create in precedenza.

## Licenza e Utilizzo

Sentiti libero di scaricare, utilizzare e modificare questo progetto per i tuoi scopi. È un ottimo punto di partenza per chiunque voglia imparare Django e Bootstrap.
