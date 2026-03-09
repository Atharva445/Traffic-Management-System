import TrafficSignal from "./TrafficSignal";

export default function LaneCard({ lane, data }) {

  if (!data) return null;

  return (
    <div style={{ background: "rgba(0, 0, 0, 1)k", padding: "10px", borderRadius: "10px" }}>

      <h3>{lane.toUpperCase()}</h3>

      <p>Vehicles: {data.vehicles}</p>
      <p>Density: {data.density}</p>
      <p>Timer: {data.time}s</p>

      <TrafficSignal signal={data.signal} />

    </div>
  );
}