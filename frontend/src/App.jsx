import { useState } from "react";
import Dashboard from "./pages/Dashboard";

function App() {

  const [file, setFile] = useState(null);

  const removeEmergency = async () => {

  await fetch("http://localhost:5000/api/traffic/remove-emergency", {
    method: "POST"
  });

  alert("Emergency video removed");

  // force dashboard refresh
  window.location.reload();
};

  const uploadEmergency = async () => {

    if (!file) {
      alert("Please select an emergency video");
      return;
    }

    const formData = new FormData();
    formData.append("video", file);

    await fetch("http://localhost:5000/api/traffic/upload-emergency", {
      method: "POST",
      body: formData
    });

    alert("Emergency video uploaded successfully");
  };

  return (
    <div>

      {/* Emergency Upload Panel */}
      <div style={{
        padding:"15px",
        background:"#222",
        color:"white",
        display:"flex",
        gap:"10px",
        alignItems:"center"
      }}>

        <h3>Emergency Control</h3>

        <input
          type="file"
          accept="video/*"
          onChange={(e)=>setFile(e.target.files[0])}
        />

        <button onClick={uploadEmergency}>
          Upload Emergency Video
        </button>

        <button onClick={removeEmergency}>
          Remove Emergency
        </button>

      </div>

      {/* Existing Dashboard */}
      <Dashboard />

    </div>
  );
}

export default App;