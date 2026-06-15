const video = document.getElementById("video");
const canvas = document.getElementById("canvas");
const message = document.getElementById("message");

navigator.mediaDevices.getUserMedia({ video: true })
.then(stream => {
video.srcObject = stream;
})
.catch(err => {
console.log("Camera error:", err);
});

function capture(){

const empID = document.getElementById("empID").value;

if(empID === ""){
message.innerText = "Enter Employee ID";
return;
}

const context = canvas.getContext("2d");

canvas.width = video.videoWidth;
canvas.height = video.videoHeight;

context.drawImage(video,0,0);

const image = canvas.toDataURL("image/png");

sendToServer(empID,image);

}

function sendToServer(empID,image){

fetch("http://localhost:5000/attendance",{

method:"POST",
headers:{
"Content-Type":"application/json"
},

body: JSON.stringify({
id:empID,
photo:image
})

})
.then(res=>res.json())
.then(data=>{
message.innerText=data.message;
})
.catch(err=>{
console.log(err);
});

}