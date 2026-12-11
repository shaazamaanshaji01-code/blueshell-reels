# family: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd032', 'non_swimmers', 'A', 'balcony', 'ജലത്തിൽ നീന്തൽ അറിയാത്തവരുടെ സുരക്ഷ', [('A', 'wide', 'വിവേക്, ഓപ്പൺ ഡെക്കിൽ ഇരിക്കുമ്പോൾ നീന്തൽ അറിയാത്തവർക്ക് ലൈഫ് ജാക്കറ്റ് നിർബന്ധമാണ്.'), ('V', 'V', 'അമ്മൂ, ആത്യന്തിക സാഹചര്യത്തിൽ ഇത് മാത്രമല്ലേ ഏറ്റവും പ്രധാനം?'), ('A', 'A', 'ഇത് സ്വയം ഉറപ്പാക്കുക, എല്ലാവർക്കും സൈസ് ശരിയോ എന്ന് വ്യക്തമാക്കി എടുക്കണം.'), ('V', 'wide', 'സുരക്ഷാ ഉപകരണം ഉണ്ടെങ്കിൽ മാത്രം വിശ്രമിക്കുക.')],
 'സുരക്ഷ ഉണ്ടോ \nവിശ്രമിക്കാം', topics.CTAS['family'][0], theme='crm',
 cap_ml='നീന്തൽ അറിയാത്തവർക്ക് ഓപ്പൺ ഡെക്കിൽ ലൈഫ് ജാക്കറ്റ് നിർബന്ധമാണ്. ഇത് സ്വയം ഉറപ്പാക്കുക. സൈസ് ശരിയോ എന്ന് ചോദിക്കുക. നിങ്ങൾക്ക് ഇത് വേണോ?',
 cap_en='Non-swimmers must wear life jackets on open decks. Ensure you have one. Check the size. Do you need one?',
 cap_mg='Non-swimmers need life jackets on deck. Ensure you have one. Check size. Do you need one?')

duo('fmt033', 'kids_small', 'B', 'home', '3 കാര്യം: കുട്ടികൾക്കായി ചോദിക്കേണ്ടത്', [('A', 'wide', 'അരുണേ, കുട്ടികൾക്ക് ഉചിതമായ ഭക്ഷണം ലഭ്യമോ എന്ന് ചോദിക്കണം.'), ('V', 'V', 'സ്നേഹേ, മൈൽഡ് ഫുഡ് മാത്രമേ കുട്ടികൾക്ക് കഴിക്കാൻ പറ്റൂ എന്ന് അറിയാമോ?'), ('A', 'A', 'ഭക്ഷണ പട്ടിക മുൻപായി നോക്കി, വേണ്ടതേതെങ്കിലും മാറ്റം വേണമെന്ന് ചോദിച്ച് രേഖപ്പെടുത്തി വാങ്ങണം.'), ('V', 'wide', 'ഭക്ഷണം ശരിയാക്കിയാൽ കുട്ടികൾക്ക് സന്തോഷം.')],
 'ഭക്ഷണം ശരിയാക്കി \nയാത്ര തുടങ്ങി', topics.CTAS['family'][0], theme='tip',
 cap_ml='കുട്ടികൾക്ക് ഉചിതമായ ഭക്ഷണം ലഭ്യമാണോ എന്ന് ചോദിക്കണം. മൈൽഡ് ഫുഡ് മാത്രം. ഭക്ഷണ പട്ടിക മുൻപായി നോക്കുക. നിങ്ങളുടെ കുട്ടികൾക്ക് എന്താണ് ഇഷ്ടം?',
 cap_en='Ask if mild food is available for kids. Check the menu in advance. What do your kids like?',
 cap_mg='Ask for mild food for kids. Check menu in advance. What do your kids like?')
