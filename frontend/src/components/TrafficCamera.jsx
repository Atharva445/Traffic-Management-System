import { useRef, useState, useEffect } from "react";
import axios from "axios";

export default function TrafficCamera({ lane }) {

  const streamUrl = `http://localhost:5000/api/traffic/stream/${lane}`;

  const canvasRef = useRef(null);
  const imgRef = useRef(null);

  const [drawing, setDrawing] = useState(false);
  const [start, setStart] = useState(null);

  useEffect(() => {

    const canvas = canvasRef.current;
    const img = imgRef.current;

    const resizeCanvas = () => {
      canvas.width = img.clientWidth;
      canvas.height = img.clientHeight;
    };

    resizeCanvas();
    window.addEventListener("resize", resizeCanvas);

    return () => window.removeEventListener("resize", resizeCanvas);

  }, []);

  const getPos = (e) => {
    const rect = canvasRef.current.getBoundingClientRect();

    return {
      x: e.clientX - rect.left,
      y: e.clientY - rect.top
    };
  };

  const handleMouseDown = (e) => {
    setDrawing(true);
    setStart(getPos(e));
  };

  const handleMouseMove = (e) => {

    if (!drawing) return;

    const ctx = canvasRef.current.getContext("2d");
    const pos = getPos(e);

    ctx.clearRect(0,0,canvasRef.current.width,canvasRef.current.height);

    ctx.strokeStyle = "red";
    ctx.lineWidth = 2;

    ctx.strokeRect(
      start.x,
      start.y,
      pos.x - start.x,
      pos.y - start.y
    );
  };

  const handleMouseUp = (e) => {

  if (!start) return;

  const rect = canvasRef.current.getBoundingClientRect();

  const endX = e.clientX - rect.left;
  const endY = e.clientY - rect.top;

  const roi = {
    lane,
    x1: Math.min(start.x, endX) / rect.width,
    y1: Math.min(start.y, endY) / rect.height,
    x2: Math.max(start.x, endX) / rect.width,
    y2: Math.max(start.y, endY) / rect.height
  };

  console.log("ROI SENT:", roi);

  axios.post("http://localhost:5000/api/traffic/set-roi", roi);

  setDrawing(false);

  const ctx = canvasRef.current.getContext("2d");
  ctx.clearRect(0,0,canvasRef.current.width,canvasRef.current.height);
};

  return (
    <div style={{position:"relative"}}>

      <img
        ref={imgRef}
        src={streamUrl}
        style={{width:"100%", borderRadius:"10px"}}
        alt="traffic"
      />

      <canvas
        ref={canvasRef}
        style={{
          position:"absolute",
          top:0,
          left:0,
          width:"100%",
          height:"100%",
          cursor:"crosshair"
        }}
        onMouseDown={handleMouseDown}
        onMouseMove={handleMouseMove}
        onMouseUp={handleMouseUp}
      />

    </div>
  );
}