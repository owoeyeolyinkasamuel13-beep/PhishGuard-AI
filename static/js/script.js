// ==============================
// PHISHGUARD AI
// ==============================

const form = document.getElementById("emailForm");

const loading = document.getElementById("loading");

const results = document.getElementById("results");

const prediction = document.getElementById("prediction");

const confidence = document.getElementById("confidence");

const riskScore = document.getElementById("riskScore");

const riskLevel = document.getElementById("riskLevel");

const analysisSummary = document.getElementById("analysisSummary");

const progressCircle = document.getElementById("progressCircle");

const gaugeValue = document.getElementById("gaugeValue");

const reasonList = document.getElementById("reasonList");

const urlCount = document.getElementById("urlCount");
const keywordCount = document.getElementById("keywordCount");
const emailCount = document.getElementById("emailCount");
const ipCount = document.getElementById("ipCount");
const htmlCount = document.getElementById("htmlCount");

const emailFile = document.getElementById("emailFile");

const selectedFile = document.getElementById("selectedFile");

const emailBox = document.getElementById("email");

const removeFile = document.getElementById("removeFile");

let riskChart = null;

const emailPreview = document.getElementById("emailPreview");

const historyBody = document.querySelector("#historyTable tbody");

const downloadReport = document.getElementById("downloadReport");

removeFile.addEventListener("click", function(){

    emailFile.value = "";

    emailBox.value = "";

    selectedFile.textContent = "No file selected";

});

emailFile.addEventListener("change", function () {

    const file = this.files[0];

    if (!file) return;

    selectedFile.innerHTML =
    `<i class="fa-solid fa-file-lines"></i> ${file.name}`;

    const reader = new FileReader();

    reader.onload = function (event) {

        emailBox.value = event.target.result;

    };

    reader.readAsText(file);

});

const dropZone = document.getElementById("dropZone");

dropZone.addEventListener("dragover", function(e){

    e.preventDefault();

    dropZone.classList.add("dragover");

});

dropZone.addEventListener("dragleave", function(){

    dropZone.classList.remove("dragover");

});

dropZone.addEventListener("drop", function(e){

    e.preventDefault();

    dropZone.classList.remove("dragover");

    const file = e.dataTransfer.files[0];

    if(!file) return;

    emailFile.files = e.dataTransfer.files;

    selectedFile.innerHTML =
    `<i class="fa-solid fa-file-lines"></i> ${file.name}`;

    const reader = new FileReader();

    reader.onload = function(event){

        emailBox.value = event.target.result;

    };

    reader.readAsText(file);

});

form.addEventListener("submit", async function(e){

    e.preventDefault();

    // Hide old results
    results.classList.add("hidden");

    // Show loading
    loading.classList.remove("hidden");

    const formData = new FormData(form);

    try{

        const response = await fetch("/predict",{

            method:"POST",

            body:formData

        });

        const data = await response.json();

        // Hide loading
        loading.classList.add("hidden");

        if(data.success){

           prediction.textContent = data.prediction;

           if(data.prediction==="Phishing"){

                prediction.style.color="#EF4444";

            }else{

                prediction.style.color="#22C55E";

            }

            confidence.textContent = data.confidence + "%";
            const percentage = Number(data.confidence);

            gaugeValue.textContent = percentage + "%";

            const radius = 90;

            const circumference = 2 * Math.PI * radius;

            const offset = circumference - (percentage / 100) * circumference;

            progressCircle.style.strokeDashoffset = offset;        
            riskScore.textContent = data.risk_score;

            riskLevel.textContent=data.risk_level;

            const meter = document.getElementById("meterFill");

            let score = Number(data.risk_score);

            if(score > 100){

                score = 100;

            }

            meter.style.width = score + "%";

            switch(data.risk_level){

                case "High":

                    riskLevel.style.color="#EF4444";

                    break;

                case "Medium":

                    riskLevel.style.color="#FACC15";

                    break;

                default:

                    riskLevel.style.color="#22C55E";

                }

                 analysisSummary.textContent =
                 `This email was classified as ${data.prediction} with ${data.confidence}% confidence. The Hybrid CNN model assigned a risk score of ${data.risk_score}, resulting in a ${data.risk_level.toLowerCase()} risk level.`;



                emailPreview.textContent = emailBox.value;

                // =========================
                // Detection Reasons
                // =========================

                reasonList.innerHTML = "";

                if(data.reasons && data.reasons.length > 0){

                    data.reasons.forEach(reason => {

                        reasonList.innerHTML += `
                            <li>
                                <i class="fa-solid fa-circle-check"></i>
                                ${reason}
                            </li>
                        `;

                    });

                }else{

                    reasonList.innerHTML = `
                        <li>
                            <i class="fa-solid fa-circle-check"></i>
                            No suspicious indicators detected.
                        </li>
                    `;

                }  

                // =========================
                // Feature Statistics
                // =========================

                animateCounter(urlCount, data.url_count);

                animateCounter(keywordCount, data.suspicious_keyword_count);

                animateCounter(emailCount, data.email_address_count);

                animateCounter(ipCount, data.ip_address_count);

                animateCounter(htmlCount, data.html_tag_count);

                const ctx = document.getElementById("riskChart");

                if(riskChart){

                   riskChart.destroy();

                }

                riskChart = new Chart(ctx,{

                    type:"bar",

                    data:{

                        labels:[

                            "URLs",

                            "Keywords",

                            "Email Addresses",

                            "IP Addresses",

                            "HTML Tags"

                        ],

                        datasets:[{

                            label:"Detected Indicators",

                            data:[

                                data.url_count,

                                data.suspicious_keyword_count,

                                data.email_address_count,

                                data.ip_address_count,

                                data.html_tag_count

                           ],

                            backgroundColor:[

                                 "#00C8FF",

                                 "#3B82F6",

                                 "#10B981",

                                 "#FACC15",

                                 "#EF4444"

                            ],

                            borderRadius:8

                       }]

                    },

                    options:{

                        responsive:true,

                        maintainAspectRatio:false,

                        plugins:{

                            legend:{

                                 display:false

                            }

                        },

                        scales:{

                             y:{

                                beginAtZero:true

                             }

                        }

                    }

                });


                const row = document.createElement("tr");

                const today = new Date().toLocaleString();

                row.innerHTML = `

                <td>${today}</td>

                <td>${data.prediction}</td>

                <td>${data.confidence}%</td>

                <td>${data.risk_level}</td>

                `;

                historyBody.prepend(row);

                results.classList.remove("hidden");

                animateCards();

        }else{

            alert(data.message);

        }

    }catch(error){

        loading.classList.add("hidden");

        alert("Something went wrong.");

        console.error(error);

    }

});


function animateCounter(element, endValue){

    let startValue = 0;

    const duration = 1000;

    const increment = Math.max(1, Math.ceil(endValue / 40));

    const timer = setInterval(function(){

        startValue += increment;

        if(startValue >= endValue){

            startValue = endValue;

            clearInterval(timer);

        }

        element.textContent = startValue;

    }, duration / 40);

}


function animateCards(){

    const cards = document.querySelectorAll(

        ".result-card, .feature-card, .summary-card, .reason-card, .chart-card, .performance-card"

    );

    cards.forEach((card,index)=>{

        card.classList.remove("show-card");

        setTimeout(()=>{

            card.classList.add("show-card");

        }, index * 120);

    });

}


downloadReport.addEventListener("click", () => {

    const { jsPDF } = window.jspdf;

    const pdf = new jsPDF();

    pdf.setFontSize(22);
    pdf.text("PHISHGUARD AI", 20, 20);

    pdf.setFontSize(12);
    pdf.text("Email Phishing Detection Report", 20, 30);

    pdf.line(20,35,190,35);

    pdf.text(`Prediction: ${prediction.textContent}`,20,50);

    pdf.text(`Confidence: ${confidence.textContent}`,20,60);

    pdf.text(`Risk Score: ${riskScore.textContent}`,20,70);

    pdf.text(`Risk Level: ${riskLevel.textContent}`,20,80);

    pdf.text("Analysis Summary:",20,100);

    const summary = pdf.splitTextToSize(
        analysisSummary.textContent,
        170
    );

    pdf.text(summary,20,110);

    pdf.text("Detection Reasons:",20,150);

    let y = 160;

    document.querySelectorAll("#reasonList li").forEach(item=>{

        pdf.text("- " + item.innerText,25,y);

        y += 10;

    });

    pdf.save("PhishGuard_Report.pdf");

});