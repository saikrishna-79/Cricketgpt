export default function Sidebar({ onSelect }) {
  return (
    <div className="w-60 bg-white border-r p-4 h-full">
      <h2 className="text-xl font-bold mb-4">CricketGPT</h2>

      <button
        onClick={() => onSelect("today matches")}
        className="w-full p-2 bg-gray-100 rounded mb-2"
      >
        Today’s Matches
      </button>

      <button
        onClick={() => onSelect("score india")}
        className="w-full p-2 bg-gray-100 rounded mb-2"
      >
        Live Scores
      </button>

      <button
        onClick={() => onSelect("stats virat kohli")}
        className="w-full p-2 bg-gray-100 rounded mb-2"
      >
        Player Stats
      </button>

      <button
        onClick={() => onSelect("history of world cup")}
        className="w-full p-2 bg-gray-100 rounded mb-2"
      >
        WC History
      </button>
    </div>
  );
}
