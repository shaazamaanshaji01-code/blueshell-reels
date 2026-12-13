# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd112', 'first_timer_route', 'A', 'houseboat', '5 മണിക്കൂർ-ൽ ശരിക്കും എന്തൊക്കെ കാണും?', [('A', 'wide', 'ബൈജൂ, റൂട്ട് എപ്പോഴും ഒരേപോലെയാണോ എന്ന് പലരും ചോദിക്കാറുണ്ട്'), ('V', 'V', 'ലക്ഷ്മീ, ബോട്ടിന്റെ സമയവും സീസണും അനുസരിച്ച് റൂട്ട് മാറും'), ('A', 'A', 'ഏതൊക്കെ സ്ഥലങ്ങൾ കാണുമെന്ന് ആദ്യം തന്നെ ചോദിച്ചു മനസ്സിലാക്കണം'), ('V', 'wide', 'റൂട്ട് വ്യക്തമായി ചോദിച്ചുറപ്പിക്കുക')],
 'റൂട്ട് ചോദിക്കുക\nകൃത്യമായി അറിയുക', topics.CTAS['route'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ റൂട്ട് എങ്ങനെയെന്ന് അറിയാമോ? ഏത് വഴിയാണ് പോകുന്നതെന്ന് മുൻകൂട്ടി ചോദിക്കണം. ഇത് നിങ്ങളുടെ യാത്രാനുഭവം മികച്ചതാക്കാൻ സഹായിക്കും.',
 cap_en='Curious about the houseboat route in Alleppey? Always ask which areas the trip will cover beforehand. This ensures you experience both the lake and canals.',
 cap_mg='Alleppey-il houseboat route enganeyennu ariyamo? Ethu vazhiyannu pokunnathu ennu munkootti chodikkanam. ee karyam ariyamo?')
