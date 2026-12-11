# shikara: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd012', 'two_hours_only', 'A', 'canal', '2 മണിക്കൂറിൽ ഷിക്കാര സമയം', [('A', 'wide', 'സുനിലേ, എനിക്ക് സമയം കുറവാണ്, ഷിക്കാരക്ക് എത്ര സമയം മതിക്കും?'), ('V', 'V', 'പ്രിയേ, അതെ, ഏത് സമയം ബോർഡിങ് ചെയ്യണം?'), ('A', 'A', 'ഷിക്കാര ചുരുങ്ങിയ റൂട്ടുകൾ, സമയം ചോദിച്ച്, വാട്സ്ആപ്പ്-ൽ ഉറപ്പാക്കുക.'), ('V', 'wide', 'പ്ലാൻ ചെയ്താൽ സമയം ലാഭം.')],
 'പ്ലാൻ ചെയ്താൽ സമയം ലാഭം\nജീവിത ജാക്കറ്റ് മറക്കണ്ട', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='ഷിക്കാര യാത്ര സമയം കുറവുള്ളവർക്കും മികച്ചതാണ്. റൂട്ടും സമയം operators-നെ വാട്സ്ആപ്പ്-ൽ ചോദിക്കുക. നിങ്ങൾക്ക് ഏറ്റവും അനുയോജ്യമായ സമയം എന്താണ്?',
 cap_en="Shikara rides fit tight schedules. Ask operators about routes and duration via WhatsApp. What's your ideal timing?",
 cap_mg='Shikara ride time kuravullavarkk best aanu. Operators-ine WhatsApp il route time nokku. Ningalude best time evide?')

duo('skd013', 'budget_visitor', 'B', 'jetty', 'ഷിക്കാര യാത്രയുടെ പ്രധാന ചോദ്യങ്ങൾ', [('A', 'wide', 'അജ്മലേ, ഷിക്കാരയിലേയ്ക്ക് പോകാൻ എന്താണ് ചോദിക്കേണ്ടത്?'), ('V', 'V', 'ഫാത്തിമാ, റൂട്ട്, സമയം, ജീവിത ജാക്കറ്റ്?'), ('A', 'A', 'റൂട്ട്, സമയം, ജീവിത ജാക്കറ്റ്, ബോർഡിങ് പോയിന്റ് വാട്സ്ആപ്പ്-ൽ ഉറപ്പാക്കൂ.'), ('V', 'wide', 'എല്ലാം എഴുതി, ഉറപ്പോടെ യാത്ര.')],
 'ചോദ്യങ്ങൾ ചോദിക്കൂ, ഉറപ്പാക്കൂ\nവാട്സ്ആപ്പ് സുരക്ഷിതം', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='ഷിക്കാര യാത്രയ്ക്ക് മുൻപ് ചോദിക്കേണ്ട കാര്യങ്ങൾ: റൂട്ട്, സമയം, ജീവിത ജാക്കറ്റ്, ബോർഡിങ് പോയിന്റ്. ഇവ വാട്സ്ആപ്പ്-ൽ ഉറപ്പാക്കൂ. നിങ്ങൾക്ക് ഏത് ചോദ്യമാണ് പ്രധാനമെന്ന്?',
 cap_en='Key questions before a shikara ride: route, duration, life jackets, boarding point. Confirm via WhatsApp. Which question matters most to you?',
 cap_mg='Shikara ride munpe chodhikkan vendi: route, time, life jacket, boarding point. WhatsApp il confirm cheyyuka. Ningalude main question enth?')

duo('skd015', 'day_trip', 'A', 'canal', 'ഒരു ദിവസം ഷിക്കാര?', [('A', 'wide', 'സുനിലേ, ഒരു ദിവസത്തെ ഷിക്കാര റൂട്ട് എങ്ങനെ തിരഞ്ഞെടുക്കാം?'), ('V', 'V', 'പ്രിയേ, എന്ത് പ്രദേശങ്ങൾ ഉൾപ്പെടും?'), ('A', 'A', 'പ്രദേശങ്ങൾ, സമയം, ജീവിത ജാക്കറ്റ്, വാട്സ്ആപ്പ്-ൽ എഴുതി ഉറപ്പാക്കൂ.'), ('V', 'wide', 'ദിവസം മുഴുവൻ, പ്ലാൻ ഉറപ്പോടെ.')],
 'റൂട്ട്, സമയം, ജാക്കറ്റ്\nവാട്സ്ആപ്പ് ൽ ഉറപ്പു', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='ഒരു ദിവസം ഷിക്കാര യാത്രയ്ക്ക് ഏത് പ്രദേശം, സമയം, ജീവിത ജാക്കറ്റ് എന്നിവ operator-നെ വാട്സ്ആപ്പ്-ൽ ചോദിക്കുക. എല്ലാം എഴുതി ഉറപ്പാക്കൂ. നിങ്ങളുടെ ദിവസം എങ്ങനെയിരിക്കും?',
 cap_en='For a day shikara trip, ask about areas, timing, life jackets via WhatsApp. Confirm everything in writing. How will your day look?',
 cap_mg='One day shikara trip area, time, life jacket WhatsApp il ask cheyyuka. Write down confirm. Ningalude day evide?')

