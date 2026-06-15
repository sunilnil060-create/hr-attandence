const video = document.getElementById("video");
const canvas = document.getElementById("canvas");
const msg = document.getElementById("msg");

navigator.mediaDevices.getUserMedia({ video: true })
.then(stream => {
    video.srcObject = stream;
})
.catch(err => {
    msg.innerText = "Camera access denied!";
});

function captureFace(){

    const name = document.getElementById("name").value;
    const empid = document.getElementById("empid").value;
    const dept = document.getElementById("department").value;

    if(name === "" || empid === "" || dept === ""){
        msg.innerText = "Please fill all fields";
        msg.style.color = "red";
        return;
    }

    const context = canvas.getContext("2d");

    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;

    context.drawImage(video,0,0);

    msg.innerText = "Face Captured Successfully!";
    msg.style.color = "green";

    const image = canvas.toDataURL("image/png");

    console.log("Captured Image:", image);

    fetch("http://localhost:5000/register",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({
            name:name,
            id:empid,
            department:dept,
            photo:image
        })

    })
    .then(res=>res.json())
    .then(data=>{
        msg.innerText = data.message;
    })
    .catch(err=>{
        msg.innerText = "Backend not connected yet (this is normal for now)";
        msg.style.color = "orange";
    });
}