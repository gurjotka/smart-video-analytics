const ws = new WebSocket("ws://localhost:8000/ws/tracks");

ws.onmessage = (event)=>{

    const tracks = JSON.parse(event.data);

    let people=0;
    let vehicles=0;

    let html="";

    tracks.forEach(track=>{

        if(track.class_name==="person")
            people++;
        else
            vehicles++;

        html+=`
        <tr>

            <td>${track.track_id}</td>

            <td>${track.class_name}</td>

            <td>${(track.confidence*100).toFixed(1)}%</td>

            <td>${track.camera_id}</td>

            <td>🟢 Tracking</td>

        </tr>
        `;

    });

    document.getElementById("people").innerHTML=people;

    document.getElementById("vehicles").innerHTML=vehicles;

    document.getElementById("tracks").innerHTML=tracks.length;

    document.getElementById("trackTable").innerHTML=html;

    document.getElementById("updated").innerHTML=
        new Date().toLocaleTimeString();

}