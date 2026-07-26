// const form = document.getElementById("interviewForm");
// const loading = document.getElementById("loading");
// const results = document.getElementById("results");
// const questionContainer = document.getElementById("questionContainer");

// form.addEventListener("submit", async (e) => {
//     e.preventDefault();

//     loading.classList.remove("hidden");
//     results.classList.add("hidden");
//     questionContainer.innerHTML = "";

//     const role = document.getElementById("role").value;
//     const skills = document.getElementById("skills").value;
//     const job_description = document.getElementById("job_description").value;

//     try {

//         const response = await fetch("http://127.0.0.1:8000/generate", {

//             method: "POST",

//             headers: {
//                 "Content-Type": "application/json"
//             },

//             body: JSON.stringify({
//                 role,
//                 skills,
//                 job_description
//             })

//         });

//         const data = await response.json();

//         loading.classList.add("hidden");
//         results.classList.remove("hidden");

//         if (data.status === "success") {

//             data.questions.forEach((item, index) => {

//                 const card = document.createElement("div");

//                 card.className = "question-card";

//                 card.innerHTML = `
//                     <h3>Question ${index + 1}</h3>

//                     <div class="badges">

//                         <span class="badge">${item.role || "General"}</span>

//                         <span class="badge">${item.difficulty || "Medium"}</span>

//                         <span class="badge">${item.type || "Technical"}</span>

//                     </div>

//                     <p>${item.question}</p>
//                 `;

//                 questionContainer.appendChild(card);

//             });

//         }

//     } catch (error) {

//         loading.classList.add("hidden");

//         alert("Unable to connect to the backend. Make sure FastAPI is running.");

//         console.error(error);

//     }

// });
const form = document.getElementById("interviewForm");
const loading = document.getElementById("loading");
const results = document.getElementById("results");
const questionContainer = document.getElementById("questionContainer");


form.addEventListener("submit", async (e) => {

    e.preventDefault();

    loading.classList.remove("hidden");
    results.classList.add("hidden");
    questionContainer.innerHTML = "";


    const role = document.getElementById("role").value;
    const skills = document.getElementById("skills").value;
    const job_description = document.getElementById("job_description").value;


    try {

        const response = await fetch("http://127.0.0.1:8000/generate", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                role: role,
                skills: skills,
                job_description: job_description

            })

        });


        // Check backend response
        if (!response.ok) {

            throw new Error(`Server Error: ${response.status}`);

        }


        const data = await response.json();


        console.log("Backend Response:", data);


        loading.classList.add("hidden");
        results.classList.remove("hidden");



        // Handle questions response

        if (data.questions) {


            data.questions.forEach((item, index) => {


                const card = document.createElement("div");

                card.className = "question-card";


                // If backend returns object
                if (typeof item === "object") {


                    card.innerHTML = `

                    <h3>
                        Question ${index + 1}
                    </h3>


                    <div class="badges">

                        <span class="badge">
                            ${item.role || role}
                        </span>


                        <span class="badge">
                            ${item.difficulty || "Medium"}
                        </span>


                        <span class="badge">
                            ${item.type || "Technical"}
                        </span>

                    </div>


                    <p>
                        ${item.question || item.text}
                    </p>

                    `;


                }

                // If backend returns simple strings
                else {


                    card.innerHTML = `

                    <h3>
                        Question ${index + 1}
                    </h3>


                    <div class="badges">

                        <span class="badge">
                            ${role}
                        </span>


                        <span class="badge">
                            Medium
                        </span>


                        <span class="badge">
                            Technical
                        </span>

                    </div>


                    <p>
                        ${item}
                    </p>

                    `;


                }


                questionContainer.appendChild(card);


            });



        }


        else {


            questionContainer.innerHTML = `

            <div class="question-card">

                <h3>No Questions Generated</h3>

                <p>
                    Backend response format is different.
                    Check console.
                </p>

            </div>

            `;


        }



    }


    catch(error) {


        loading.classList.add("hidden");


        console.error(
            "Frontend Error:",
            error
        );


        alert(
            "Something went wrong. Check browser console."
        );


    }


});