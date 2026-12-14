# ghostrig - Guida rapida in italiano

[English version](README.md)

## Guida rapida per principianti

Non serve alcuna esperienza precedente con GitHub o con il terminale di Windows. Scegli il **Metodo A** (avvio con un clic, senza comandi nel terminale) oppure il **Metodo B** (comandi da copiare e incollare nel terminale).

I comandi restano esattamente quelli della versione inglese; vengono tradotte solo le spiegazioni.

---

### Metodo A: Avvio con un clic (non servono comandi nel terminale)

#### Passo 1: Installare Python (configurazione iniziale, una sola volta)
**ghostrig** richiede Python per funzionare. Se hai già Python installato, vai al **Passo 2**.
1. Apri **[python.org/downloads](https://www.python.org/downloads/)** e fai clic sul pulsante giallo **Download Python**.
2. Apri il file di installazione scaricato.
3. **IMPORTANTE:** Prima di fare clic su *Install Now*, spunta la casella in fondo con l'etichetta **"Add python.exe to PATH"**.
4. Fai clic su **Install Now** e attendi che l'installazione finisca.

#### Passo 2: Scaricare ghostrig da GitHub e sbloccare il file
1. Scorri in alto in questa pagina GitHub, fai clic sul pulsante verde **`<> Code`** e poi su **Download ZIP**.
2. Apri la cartella **Downloads** (o **Download**) e individua `ghostrig-main.zip`.
3. **Evita il blocco di sicurezza di Windows:** Fai clic con il pulsante destro del mouse su `ghostrig-main.zip` → **Properties** → spunta la casella **Unblock** in fondo → **OK**.
4. Fai di nuovo clic con il pulsante destro del mouse su `ghostrig-main.zip` → **Extract All...** → **Extract**.

#### Passo 3: Avviare il programma
1. Apri la cartella estratta **`ghostrig-main`** e fai doppio clic su **`Avvia_Ghostrig.bat`**.
   * *Nota:* Se Windows mostra un avviso blu *"Windows protected your PC"*, fai clic su **More info** → **Run anyway**.
2. **Solo al primo avvio:** attendi 10-15 secondi mentre lo script prepara automaticamente l'ambiente.
3. Quando appare il menu, premi un tasto numerico sulla tastiera per iniziare l'analisi dell'hardware:
   * **`1`** - **1080p** (Gaming Full HD)
   * **`2`** - **1440p** (Gaming QHD - Predefinito)
   * **`3`** - **4K** (2160p Ultra / Carico elevato sulla GPU)
   * **`4`** - **Competitive** (FPS elevati / eSports)

---

### Metodo B: Guida passo per passo per PowerShell / Terminale

Se preferisci usare **ghostrig** direttamente dal terminale di Windows senza scaricare un file ZIP:

1. **Assicurati che Python e Git siano installati:**
   * Scarica **[Python 3.10+](https://www.python.org/downloads/)** (spunta **"Add python.exe to PATH"** durante l'installazione).
   * Scarica **[Git for Windows](https://git-scm.com/download/win)** e installalo con le opzioni predefinite.
2. **Apri PowerShell:** Premi **`Win + X`** sulla tastiera e fai clic su **Terminal** oppure **PowerShell**.
3. **Installa ghostrig direttamente da GitHub** (copia e incolla esattamente questo comando, poi premi **Invio** / **Enter**):
   ```powershell
   pip install git+https://github.com/matteomarra99/ghostrig.git
   ```
4. **Esegui la scansione hardware e di eventuali colli di bottiglia** con `python -m ghostrig.cli`:
   * **Profilo predefinito (1440p):**
     ```powershell
     python -m ghostrig.cli
     ```
   * **Profilo 4K Ultra (2160p):**
     ```powershell
     python -m ghostrig.cli --target-res 4k
     ```
   * **Profilo 1080p Full HD:**
     ```powershell
     python -m ghostrig.cli --target-res 1080p
     ```
   * **Profilo Competitive / eSports per FPS elevati:**
     ```powershell
     python -m ghostrig.cli --target-res competitive
     ```
   * **Esporta il rapporto hardware completo in JSON:**
     ```powershell
     python -m ghostrig.cli --target-res 4k --json
     ```
