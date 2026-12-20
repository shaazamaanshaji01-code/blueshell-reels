# family: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd294', 'joint_family', 'B', 'sunset', 'വലിയ കുടുംബത്തിന് ഡേ ക്രൂയിസ് മതിയോ?', [('A', 'wide', 'ലിജോ, വലിയ കുടുംബത്തിന് ഡേ ക്രൂയിസ് മതിയോ അതോ ഓവർനൈറ്റ്?'), ('V', 'V', 'രശ്മീ, കുടുംബത്തിന്റെ ആവശ്യങ്ങൾ പെട്ടെന്ന് നോക്കുക. സമയം അനുസരിച്ച് തീരുമാനിക്കുക.'), ('A', 'A', 'എന്താണ് നോക്കേണ്ടത്?'), ('V', 'wide', 'കുട്ടികളുടെയും പ്രായമായവരുടെയും ആരോഗ്യം, സമയം എന്നിവ നോക്കുക.'), ('V', 'V', 'ഇത് എല്ലാവർക്കും സൗകര്യകരമായ യാത്രയാക്കും.'), ('A', 'wide', 'ഞാൻ എന്റെ കുടുംബത്തോട് ചോദിച്ച് തീരുമാനിക്കാം.')],
 'കുടുംബത്തിന് ആവശ്യം\nഞാനറിയാം', topics.CTAS['family'][0], theme='crm',
 cap_ml='ആലപ്പുഴയിൽ വലിയ കുടുംബത്തിന് ഹൗസ്ബോട്ട് യാത്രയ്ക്കായി ഡേ ക്രൂയിസോ അതോ ഓവർനൈറ്റോ എന്ന് തീരുമാനിക്കാൻ കുടുംബത്തിന്റെ ആവശ്യങ്ങൾ നോക്കുക. ഇത് എല്ലാവർക്കും സൗകര്യകരമാക്കും. നിങ്ങളുടെ കുടുംബത്തിന് ഏത് വേണോ?',
 cap_en="For a large family houseboat trip in Alleppey, decide between day cruise and overnight based on your family's needs. This ensures comfort for everyone. Which one does your family need?",
 cap_mg='Alleppey-il valliya kuthumbathin houseboat trip-ku day cruise illa overnaight ennu thirumanikkkanu kuthumbathin aavashyamsa nokkan. Idu ellavarukku saukaryakaramaakkum. NIngale kuthumbathin eth veenno?')
