function proceseazaDatele() {
    // Preluarea valorilor din input-uri
    const nume = document.getElementById('nume').value;
    const email = document.getElementById('email').value;
    const curs = document.getElementById('curs').value;
    const zonaRaspuns = document.getElementById('raspuns');
    const mesajFinal = document.getElementById('mesajFinal');

    // Validare simplă
    if (nume.trim() === "" || email.trim() === "") {
        alert("Vă rugăm să completați toate câmpurile!");
        return;
    }

    // Formarea răspunsului
    const dataCurenta = new Date().toLocaleDateString('ro-RO');
    
    mesajFinal.innerHTML = `
        <strong>Salut, ${nume}!</strong><br>
        Cererea ta pentru cursul de <u>${curs}</u> a fost înregistrată cu succes.<br>
        Vom trimite detalii suplimentare la adresa: <em>${email}</em>.<br>
        <small>Data procesării: ${dataCurenta}</small>
    `;

    // Afișarea secțiunii de răspuns cu un efect vizual
    zonaRaspuns.classList.remove('hidden');
    zonaRaspuns.style.backgroundColor = "#e8f5e9";
    zonaRaspuns.style.borderLeft = "5px solid #4caf50";
}