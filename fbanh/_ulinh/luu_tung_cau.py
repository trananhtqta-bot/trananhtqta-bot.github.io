# Tao doc2.py tu doc_giong_anh.py (tai tu Drive): luu tung cau, bi ngat thi chay lai se doc tiep. Chay: PYTHONHASHSEED=0 python3 doc2.py ...
d=open('doc_giong_anh.py').read()
d=d.replace("        best = None\n","        ck = f'{args[1]}.{abs(hash(loi))}.npz'\n        best = None\n        if os.path.exists(ck):\n            z = np.load(ck); best = (z['w'], float(z['d']), str(z['n']))\n",1).replace("for lan in range(3 if do else 1):","for lan in range(0 if best else 3 if do else 1):").replace("        w, d, nghe = best\n","        w, d, nghe = best\n        np.savez(ck, w=w, d=d, n=nghe)\n")
open('doc2.py','w').write(d)
