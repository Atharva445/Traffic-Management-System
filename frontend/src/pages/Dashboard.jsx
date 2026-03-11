import { useEffect, useState } from "react";
import TrafficCamera from "../components/TrafficCamera";
import LaneCard from "../components/LaneCard";
import axios from "axios";

export default function Dashboard() {

  const [trafficData, setTrafficData] = useState({});

  const lanes = ["lane1","lane2","lane3","lane4"];

  if (trafficData?.emergency_active) {
    lanes.push("lane5");
  }
  useEffect(() => {

    const fetchData = async () => {

      const res = await axios.get("http://localhost:5000/api/traffic/data");
      setTrafficData(res.data);

    };

    fetchData();

    const interval = setInterval(fetchData, 2000);

    return () => clearInterval(interval);

  }, []);

  return (

    <div style={{
      display:"grid",
      gridTemplateColumns:"1fr 1fr",
      gap:"20px"
    }}>

      {lanes.map((lane) => (

        <div key={lane}>

          <TrafficCamera lane={lane} />

          <LaneCard
            lane={lane === "lane5" ? "Emergency Lane" : lane}
            data={trafficData[lane]}
          />

        </div>

      ))}

    </div>

  );

}