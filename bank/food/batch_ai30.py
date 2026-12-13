# food: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd139', 'first_kerala_meal', 'B', 'jetty', 'ആദ്യ കേരളം യാത്ര. ഭക്ഷണം എങ്ങനെ?', [('A', 'wide', 'അജ്മലേ, അലപ്പുഴയിൽ ആദ്യമായാണ് പോകുന്നത്. എന്ത് ഭക്ഷണം കിട്ടുമെന്ന് അറിയില്ല.'), ('V', 'V', 'ഫാത്തിമാ, സത്യത്തിൽ ഓരോ ബോട്ടിലും മെനു വ്യത്യാസപ്പെടും. ഏത് വിഭവങ്ങൾ ഉൾപ്പെടുന്നു എന്ന് ചോദിക്കണം.'), ('A', 'A', 'വാട്ട്സാപ്പിൽ മെനു അడిച്ചു എഴുത്ത് വാങ്ങി കുടുംബത്തിന് അനുയോജ്യം എന്ന് ഉറപ്പുവരുത്തുക.'), ('V', 'wide', 'മുൻ\u200cപ് ചോദിച്ചു എഴുത്ത് എടുത്തു. യാത്രയിൽ വിഷമമില്ല.')],
 'മെനു എഴുത്ത് വാങ്ങി\nയാത്ര തുടങ്ങൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='അലപ്പുഴ ബോട്ട് ഹൗസ് യാത്രക്ക് മുൻപ് മെനു ചോദിക്കാൻ മറക്കരുത്. ഓരോ ബോട്ടിലും വിഭവങ്ങൾ വ്യത്യസ്തമാകാം. നിങ്ങളുടെ കുടുംബത്തിന് പ്രിയപ്പെട്ട ഭക്ഷണം ഉണ്ടോ എന്ന് ഉറപ്പാക്കൂ.',
 cap_en="Before your Alappuzha houseboat trip, don't forget to ask about the menu. Dishes vary by boat. Make sure your family's favorite foods are available.",
 cap_mg='Alappuzha houseboat trip ku munggu menu chodikkaan makkaru. Oro boat-ilum vibavam varthyasamaakaam. Ninge kudumbathile priyappetta bhashanam undo orupakkoo.')
