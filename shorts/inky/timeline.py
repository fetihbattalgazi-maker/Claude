"""Inky short: narration timeline shared by video.py (overlay), score.py (sound) and the Remotion picture
(remotion/src/inky/timeline.json). Turkish narration (Harrison), Turkish captions."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import make_timeline, CTA_LEN

TR = {1: "Bir gece bir ahtapot tankından çıktı ve bir giderden denize kaçtı.",
      2: "Yeni Zelanda, 2016. Adı Inky'ydi ve Napier'deki Ulusal Akvaryum'da yaşıyordu.",
      3: "Bir akşam biri, tankının kapağını aralık bıraktı. Sadece birazcık.",
      4: "Inky aralıktan sıyrıldı, yere kaydı ve odanın öbür ucuna süründü.",
      5: "Sonra on beş santim genişliğinde bir gider deliği buldu ve içine süzüldü.",
      6: "Elli metrelik bir borunun sonunda yeniden okyanustaydı.",
      7: "Peki koca bir ahtapot o kadar küçük bir delikten nasıl geçer?",
      8: "Çünkü ahtapotun hiç kemiği yok. Sert olan tek yerleri gagası ve beynini saran kapsül.",
      9: "Su dolu bir balon düşün. Sıktığında, boşluk neredeyse oraya akar.",
      10: "Sert kısımlar sığarsa, ahtapotun geri kalanı da arkasından gelir.",
      11: "Sabah bakıcıların bulduğu tek şey, yerde ıslak bir izdi.",
      12: "Inky bir daha hiç dönmedi.|Bir mesaj bile bırakmadı."}
SPOKEN = {k: v.replace('|', ' ') for k, v in TR.items()}
# scenes (picture beats): hook | aquarium | lid | escape | drain + pipe | question | no bones | balloon + follows | morning | ending
SCN_S = [[1], [2], [3], [4], [5, 6], [7], [8], [9, 10], [11], [12]]
T, D, ST, TOTAL, ev = make_timeline(SPOKEN, SCN_S, os.path.join(HERE, 'audio'), lead=0.15, gap=0.25, tail=0.3,
                                    end_pad=CTA_LEN + 0.2)
CTA_AT = T[12] + D[12] + 0.45
PIC_END = CTA_AT + 0.5  # the 3D picture runs a little under the end card's circular wipe

if __name__ == '__main__':
    words = {k: [[w, round(ev(k, w), 3)] for w in dict.fromkeys(SPOKEN[k].replace(',', '').replace('.', '').replace('?', '').split())] for k in SPOKEN}
    data = {'fps': 30, 'total': TOTAL, 'cta_at': CTA_AT, 'pic_end': PIC_END, 'scenes': ST,
            'lines': {k: {'t': T[k], 'd': D[k], 'text': SPOKEN[k]} for k in T}, 'words': words}
    out = os.path.join(HERE, 'remotion', 'src', 'inky', 'timeline.json')
    json.dump(data, open(out, 'w'), ensure_ascii=False, indent=1)
    for i, s in enumerate(ST): print('scene', i, round(s, 2))
    for k in T: print(k, round(T[k], 2), round(T[k] + D[k], 2))
    print('CTA_AT', round(CTA_AT, 2), 'TOTAL', round(TOTAL, 2), 'frames', round(PIC_END * 30))
