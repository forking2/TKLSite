import { Link } from "react-router-dom";

export default function NewsPage() {
  return (
    <main className="mx-auto max-w-3xl px-5 py-16">
      <Link to="/" className="text-sm text-blue-700 hover:underline">
        ← На головну
      </Link>
      <h1 className="mt-6 text-4xl font-bold text-slate-900">Новини</h1>
      <p className="mt-4 text-slate-600">Тут буде список новин.</p>
    </main>
  );
}
