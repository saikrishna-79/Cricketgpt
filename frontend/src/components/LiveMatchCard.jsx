export default function LiveMatchCard({ match }) {
  if (!match) return null;

  return (
    <div className="bg-white p-3 rounded shadow my-3">
      <h3 className="font-bold">
        {match.team1} vs {match.team2}
      </h3>
      <p className="text-gray-600">{match.status}</p>
      <p className="text-gray-500">{match.venue}</p>
    </div>
  );
}
