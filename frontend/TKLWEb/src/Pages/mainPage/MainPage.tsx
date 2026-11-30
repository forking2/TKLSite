import React from 'react';

const MainPage = () => {
    return (
        <div className="main-page-conteiner min-h-screen flex flex-col bg-slate-50 text-slate-900">
            {/* Шапка */}
            <header className="bg-white border-b border-slate-200">
                <div className="max-w-6xl mx-auto px-4 h-16 flex items-center justify-between">
          <span className="font-bold text-lg text-blue-950">
            Тернопільський класичний ліцей
          </span>
                    <nav className="flex items-center gap-6 text-sm font-medium text-slate-600">
                        <a href="#about" className="hover:text-blue-900">Про ліцей</a>
                        <a href="#news" className="hover:text-blue-900">Новини</a>
                        <a href="#contacts" className="hover:text-blue-900">Контакти</a>
                    </nav>
                </div>
            </header>

            {/* Головний екран */}
            <main className="flex-1 ">
                <section className="bg-blue-950 text-white py-20 px-4">
                    <div className="max-w-4xl mx-auto text-center space-y-6 ">
                        <h1 className="text-3xl sm:text-5xl font-bold leading-tight">
                            Від успіху в навчанні — <br />
                            <span className="text-amber-400">до успіху в житті!</span>
                        </h1>
                        <p className="text-blue-100 text-base sm:text-lg max-w-xl mx-auto">
                            Сучасна освіта, поглиблене вивчення іноземних мов та розвиток кожного учня.
                        </p>
                        <div className="flex justify-center gap-4 pt-2">
                            <a
                                href="https://eschool-ua.com/"
                                target="_blank"
                                rel="noreferrer"
                                className="px-6 py-3 rounded-xl bg-amber-400 text-blue-950 font-semibold hover:bg-amber-300 transition"
                            >
                                Єдина школа
                            </a>
                            <a
                                href="#news"
                                className="px-6 py-3 rounded-xl bg-white/10 border border-white/20 hover:bg-white/15 transition"
                            >
                                Останні новини
                            </a>
                        </div>
                    </div>
                </section>

                {/* Коротко в цифрах */}
                <section id="about" className="py-12 px-4 max-w-6xl mx-auto">
                    <div className="grid grid-cols-3 gap-4 text-center">
                        <div className="bg-white p-6 rounded-2xl border border-slate-200">
                            <div className="text-2xl sm:text-3xl font-bold text-blue-950">648</div>
                            <div className="text-xs sm:text-sm text-slate-500 mt-1">Учнів</div>
                        </div>
                        <div className="bg-white p-6 rounded-2xl border border-slate-200">
                            <div className="text-2xl sm:text-3xl font-bold text-blue-950">52</div>
                            <div className="text-xs sm:text-sm text-slate-500 mt-1">Вчителі</div>
                        </div>
                        <div className="bg-white p-6 rounded-2xl border border-slate-200">
                            <div className="text-2xl sm:text-3xl font-bold text-blue-950">22</div>
                            <div className="text-xs sm:text-sm text-slate-500 mt-1">Класи</div>
                        </div>
                    </div>
                </section>

                {/* Новини */}
                <section id="news" className="py-12 px-4 max-w-6xl mx-auto">
                    <h2 className="text-2xl font-bold text-slate-900 mb-6">Новини ліцею</h2>
                    <div className="grid md:grid-cols-3 gap-6">
                        {[
                            {
                                date: '18.11.2026',
                                title: 'Срібна медаль на виставці «Сучасні заклади освіти»',
                                text: 'Відзнака за впровадження екологічної освіти в епоху цифрових змін.',
                            },
                            {
                                date: '05.11.2026',
                                title: 'Співпраця зі Штудієнколегом Саксонія-Ангальт',
                                text: 'Підписано меморандум про партнерство та мовні обміни в Німеччині.',
                            },
                            {
                                date: '24.10.2026',
                                title: 'Волонтерська підтримка для 68-ї бригади',
                                text: 'Дякуємо учням, батькам та вчителям за черговий збір для ЗСУ.',
                            },
                        ].map((item, idx) => (
                            <div
                                key={idx}
                                className="bg-white p-6 rounded-2xl border border-slate-200 flex flex-col justify-between"
                            >
                                <div>
                                    <span className="text-xs text-slate-400">{item.date}</span>
                                    <h3 className="font-bold text-lg text-slate-900 mt-1">{item.title}</h3>
                                    <p className="text-sm text-slate-600 mt-2">{item.text}</p>
                                </div>
                                <a href="#news" className="text-sm font-semibold text-blue-900 mt-4 inline-block hover:underline">
                                    Детальніше →
                                </a>
                            </div>
                        ))}
                    </div>
                </section>
            </main>

            {/* Підвал */}
            <footer id="contacts" className="bg-blue-950 text-slate-300 py-8 px-4 mt-12">
                <div className="max-w-6xl mx-auto flex flex-col sm:flex-row justify-between items-center gap-4 text-sm">
                    <div>м. Тернопіль, вул. Вербицького, 3 • (0352) 26-19-20</div>
                    <div className="text-slate-400">© 2026 Тернопільський класичний ліцей</div>
                </div>
            </footer>
        </div>
    );
};

export default MainPage;