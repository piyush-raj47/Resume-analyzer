const form = document.getElementById("uploadForm");

form.addEventListener("submit", async (e) => {

    e.preventDefault();

    const file = document.getElementById("resume").files[0];

    if (!file) {
        alert("Please select a PDF.");
        return;
    }

    const formData = new FormData();

    formData.append("resume", file);

    document.getElementById("loading").style.display = "block";
    document.getElementById("result").style.display = "none";

    try {

        const response = await fetch("/analyze", {

            method: "POST",

            body: formData

        });

        const data = await response.json();

        document.getElementById("loading").style.display = "none";

        if (data.error) {

            alert(data.error);

            return;

        }

        document.getElementById("result").style.display = "block";

        document.getElementById("atsScore").innerHTML =
            data.ats_score + "/100";

        document.getElementById("resumeScore").innerHTML =
            data.analysis.resume_score + "/100";

        document.getElementById("summary").innerHTML =
            data.analysis.summary;

        fillList("strengths", data.analysis.strengths);

        fillList("weaknesses", data.analysis.weaknesses);

        fillList("suggestions", data.analysis.suggestions);

        fillTable(data.ats_breakdown);

    }

    catch (error) {

        document.getElementById("loading").style.display = "none";

        console.log(error);

        alert("Server Error");

    }

});


function fillList(id, items) {

    const list = document.getElementById(id);

    list.innerHTML = "";

    items.forEach(item => {

        const li = document.createElement("li");

        li.innerHTML = item;

        list.appendChild(li);

    });

}


function fillTable(data) {

    const tbody = document.querySelector("#atsTable tbody");

    tbody.innerHTML = "";

    for (let key in data) {

        const row = document.createElement("tr");

        row.innerHTML = `
            <td>${key}</td>
            <td>${data[key]}</td>
        `;

        tbody.appendChild(row);

    }

}