import { Route, Routes } from "react-router-dom";
import MainPage from "./Pages/mainPage/MainPage";
import NewsPage from "./Pages/newsPage/NewsPage";

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<MainPage />} />
      <Route path="/news" element={<NewsPage />} />
    </Routes>
  );
}
