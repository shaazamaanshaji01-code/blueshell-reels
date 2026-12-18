# route: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd272', 'lake_vs_canal', 'B', 'canal', 'വെമ്പനാട് കായലാണോ അതോ നാട്ടിൻപുറത്തെ\nതോടുകളാണോ കൂടുതൽ ഭംഗി?', [('A', 'wide', 'സുനിലേ, ആലപ്പുഴയിൽ വെമ്പനാട് കായൽ കാണുന്നതാണോ അതോ ഉൾനാടൻ തോടുകൾ കാണുന്നതാണോ നല്ലത്?'), ('V', 'V', 'പ്രിയേ, രണ്ടിനും രണ്ട് ഭംഗിയാണ്, പക്ഷെ നിങ്ങളുടെ താല്പര്യം ബോട്ട് ഓപ്പറേറ്ററോട് പറയണം.'), ('A', 'A', 'അവർക്ക് ഇഷ്ടമുള്ള വഴിയിലൂടെയല്ലേ ബോട്ട് കൊണ്ടുപോവുക?'), ('V', 'wide', 'പലപ്പോഴും വലിയ കായലിലൂടെയാകും യാത്ര, ഗ്രാമകാഴ്ചകൾ വേണമെങ്കിൽ അത് പ്രത്യേകം ചോദിക്കണം.'), ('V', 'V', 'ചെറിയ തോടുകളിലൂടെ എല്ലാ വലിയ ബോട്ടുകൾക്കും പോകാൻ കഴിയില്ല എന്ന കാര്യവും ശ്രദ്ധിക്കണം.'), ('A', 'wide', 'അപ്പോൾ റൂട്ട് ചോദിക്കുമ്പോൾ ഏതൊക്കെ ഏരിയ കാണിക്കുമെന്ന് എഴുതി വാങ്ങണം അല്ലെ?')],
 'നിങ്ങളുടെ താല്പര്യം\nനേരത്തെ അറിയിക്കുക', topics.CTAS['route'][0], theme='new',
 cap_ml='വെമ്പനാട് കായൽ കാണണോ അതോ ഉൾനാടൻ തോടുകൾ കാണണോ? നിങ്ങളുടെ താല്പര്യം അനുസരിച്ച് വേണം റൂട്ട് തീരുമാനിക്കാൻ. എല്ലാ ബോട്ടുകളും ഒരേ വഴിയല്ല പോകുന്നത്. ഈ വിവരം ഉപകാരപ്പെട്ടോ?',
 cap_en='Vembanad lake or narrow canals? Each has its own beauty. Make sure to tell your preference to the operator before the trip. Did you find this helpful?',
 cap_mg='Vembanad lake aano thodukal aano nallath? Ningalkku ishtamulla route chodichu urappikkaan marakkaruthu. Ee video upakarappetto?')
