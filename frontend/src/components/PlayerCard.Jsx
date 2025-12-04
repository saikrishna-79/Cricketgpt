export default function PlayerCard({ player }) {
  if (!player) return null;

  return (
    <div className="bg-white p-4 rounded shadow my-3">
      <h2 className="font-bold text-lg">{player.name}</h2>
      <p>Role: {player.role}</p>
      <p>Batting: {player.battingStyle}</p>
      <p>Bowling: {player.bowlingStyle}</p>
    </div>
  );
}
