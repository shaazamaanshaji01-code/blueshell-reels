# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd098', 'budget_visitor', 'A', 'houseboat', 'യാത്ര ചെയ്യുമ്പോൾ എന്ത് ചോദിക്കണം?', [('A', 'wide', 'ബൈജൂ, പലർക്കും ബോർഡിങ് പോയിന്റ് ഏതാണെന്ന് സംശയമുണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് എവിടെയാണ് കൃത്യമായി ചോദിക്കേണ്ടത്?'), ('A', 'A', 'യാത്രയ്ക്ക് മുൻപ് വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും എഴുതി വാങ്ങി സൂക്ഷിക്കുക.')],
 'എല്ലാ കാര്യങ്ങളും\nവാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക', topics.CTAS['shikara'][0], theme='new',
 cap_ml='ബോർഡിങ് പോയിന്റ് എവിടെയാണെന്ന് പലർക്കും കൃത്യമായി അറിയാറില്ല. യാത്രയ്ക്ക് മുൻപ് തന്നെ ഇത് ചോദിച്ചു മനസ്സിലാക്കുന്നത് നന്ന്. നിങ്ങളുടെ അടുത്ത യാത്രയ്ക്ക് ബോർഡിങ് പോയിന്റ് എവിടെയാണെന്ന് ചോദിച്ചോ?',
 cap_en='Unsure about the exact boarding point? Always get the location and details confirmed in writing before starting.',
 cap_mg='Boarding point evideyannennu palarkkum krithyamayi ariyarita. Yatraku munpu thanne ith chodichu manasilakkunathu nannu. Ningalude adutha yatraku boarding point evideyannennu chodicho?')
