export default function TrafficSignal({ signal }) {

  let color = "red";

  if (signal === "GREEN") {
    color = "green";
  } 
  else if (signal === "YELLOW") {
    color = "yellow";
  }

  return (
    <div
      style={{
        width: "30px",
        height: "30px",
        borderRadius: "50%",
        backgroundColor: color,
        marginTop: "10px",
        transition: "background-color 0.5s ease"
      }}
    />
  );
}