import os
import plenopticam as pcam

def generate_refocused_image(lfp_path, alpha):
    print(f"Initializing PlenoptiCam for: {lfp_path}")
    
    # 1. コンフィグとステータスオブジェクトの準備
    cfg = pcam.cfg.PlenopticamConfig()
    sta = pcam.misc.PlenopticamStatus()
    cfg.default_values()
    
    # 2. 入力ファイルの設定
    # ※抽出済みのPNGやJSONではなく、オリジナルの .lfp / .lfr ファイルを指定します
    cfg.params[cfg.lfp_path] = lfp_path
    
    # 3. 処理オプションの設定
    cfg.params[cfg.opt_refo] = True  # リフォーカス処理を有効化
    
    # alpha値（リフォーカス範囲）の指定
    # plenopticamでは [開始値, 終了値, 生成する枚数] のリストで指定します
    # 今回は指定された1枚だけを生成するため、開始と終了を同じにします
    cfg.params[cfg.ref_rang] = [alpha, alpha, 1]
    
    # もし超解像（サブピクセル精度のリファインメント）をかけたい場合はTrue
    # cfg.params[cfg.opt_refo_refi] = True 
    
    # 4. パイプラインの実行
    # 内部で Reader -> Calibrator -> Aligner -> Refocuser が順に実行されます
    try:
        print(f"Refocusing with alpha = {alpha}...")
        
        # PlenopticamCore またはメインアプリケーションを呼び出す
        # （バージョンによって内部のメインクラス名が異なる場合の対策）
        if hasattr(pcam.core, 'PlenoptiCam'):
            app = pcam.core.PlenoptiCam(cfg, sta)
        else:
            app = pcam.core.PlenopticamCore(cfg, sta)
            
        app.main()
        
        # 成功すると、元のファイルと同じディレクトリに専用のフォルダが作成され保存されます
        print("Success! Check the output directory.")
        
    except Exception as e:
        print(f"\n[Error occurred] {e}")
        print("※ plenopticam の実行には、対象ファイルと同じフォルダに White Image（caldata-***.tar）が配置されている必要がある場合があります。")

if __name__ == "__main__":
    # 対象ファイル (Stanford Archive からDLした大元の .lfp / .lfr ファイルを指定)
    target_lfp = r"E:\TUKUMOSOFTWARE\WORKSPACE\Project_LLF\lightfield-extractor\sampledata\flowers_plants\flowers_plants_1.lfp"
    
    # 合わせたいピント位置 (alpha)
    target_alpha = 0.5
    
    generate_refocused_image(target_lfp, target_alpha)