import useTrafficData from "../hooks/useTrafficData";
import TrafficCamera from "../components/TrafficCamera";
import LaneCard from "../components/LaneCard";

export default function Dashboard() {

  const data = useTrafficData();

  const lanes = ["lane1", "lane2", "lane3", "lane4"];

  return (
    <div style={{ padding: "20px" }}>

      <h1>Smart Traffic Management System</h1>

      <div
        style={{
          display: "grid",
          gridTemplateColumns: "1fr 1fr",
          gap: "20px"
        }}
      >
        {lanes.map((lane) => (
          <div key={lane}>

            <TrafficCamera lane={lane} />

            <LaneCard lane={lane} data={data?.[lane]} />

          </div>
        ))}
      </div>

    </div>
  );
}