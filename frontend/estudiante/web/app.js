async function listarEstudiantes() {
    const res = await fetch(API_BASE + ENDPOINTS.read_all);
    const data = await res.json();
    const lista = document.getElementById("listaEstudiantes");
    lista.innerHTML = "";
    data.forEach(e => {
        const item = document.createElement("li");
        item.textContent = `ID: ${e.id} - ${e.nombres} ${e.apellidos} - ${e.correo} - ${e.carrera} (Semestre ${e.semestre})`;
        lista.appendChild(item);
    });
}

document.getElementById("formEstudiante").addEventListener("submit", async function(e) {
    e.preventDefault();
    const body = {
        nombres: document.getElementById("nombres").value,
        apellidos: document.getElementById("apellidos").value,
        correo: document.getElementById("correo").value,
        carrera: document.getElementById("carrera").value,
        semestre: parseInt(document.getElementById("semestre").value)
    };
    await fetch(API_BASE + ENDPOINTS.create, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(body)
    });
    alert("Estudiante creado.");
    listarEstudiantes();
    mostrarSeccion('lista');
});

async function buscarEstudiante() {
    const id = document.getElementById("idBuscar").value;
    const res = await fetch(API_BASE + ENDPOINTS.read_one.replace("{id}", id));
    if (res.ok) {
        const data = await res.json();
        document.getElementById("nombresAccion").value = data.nombres;
        document.getElementById("apellidosAccion").value = data.apellidos;
        document.getElementById("correoAccion").value = data.correo;
        document.getElementById("carreraAccion").value = data.carrera;
        document.getElementById("semestreAccion").value = data.semestre;
        mostrarSeccion('acciones');
        alert("Estudiante cargado para edición.");
    } else {
        alert("Estudiante no encontrado.");
    }
}

async function actualizarEstudiante() {
    const id = document.getElementById("idBuscar").value;
    const body = {
        nombres: document.getElementById("nombresAccion").value,
        apellidos: document.getElementById("apellidosAccion").value,
        correo: document.getElementById("correoAccion").value,
        carrera: document.getElementById("carreraAccion").value,
        semestre: parseInt(document.getElementById("semestreAccion").value)
    };
    const res = await fetch(API_BASE + ENDPOINTS.update.replace("{id}", id), {
        method: "PUT",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(body)
    });
    const result = await res.json();
    alert(result.mensaje || "Actualizado");
    listarEstudiantes();
    mostrarSeccion('lista');
}

async function eliminarEstudiante() {
    const id = document.getElementById("idBuscar").value;
    const res = await fetch(API_BASE + ENDPOINTS.delete.replace("{id}", id), {
        method: "DELETE"
    });
    const result = await res.json();
    alert(result.mensaje || "Eliminado");
    listarEstudiantes();
    mostrarSeccion('lista');
}

function mostrarSeccion(id) {
    document.querySelectorAll(".seccion").forEach(s => s.style.display = "none");
    document.getElementById(id).style.display = "block";
}

listarEstudiantes();
mostrarSeccion('crear');
