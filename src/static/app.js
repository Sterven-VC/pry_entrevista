document.getElementById("loadBtn").addEventListener("click", loadUsers);

async function loadUsers() {
    const container = document.getElementById("users");
    container.innerHTML = "Cargando";

    try {
        const response = await fetch("/api/people?results=10");
        const json = await response.json();

        container.innerHTML = "";

        json.data.forEach(persona => {
            const card = document.createElement("div");
            card.className = "card";

            card.innerHTML = `
                <img src="${persona.fotografia}" alt="foto">
                <h3>${persona.nombre}</h3>
                <p><b>Género:</b> ${persona.genero}</p>
                <p><b>Ubicación:</b> ${persona.ubicacion}</p>
                <p><b>Email:</b> ${persona.correo}</p>
                <p><b>Nacimiento:</b> ${persona.fecha_nacimiento}</p>
            `;

            container.appendChild(card);
        });

    } catch (error) {
        container.innerHTML = "Error al cargar datos";
        console.error(error);
    }
}
