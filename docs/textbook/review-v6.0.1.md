# Spring Boot 入門 v6.0.1 の確認箇所

ページ番号はPDFの先頭を1ページと数えています。スライド番号も表紙を含みます。リポジトリを手元で開くと、各リンクからHTMLの該当箇所へ移動できます。

- [本冊](../../output/pdf/v6.0.1/textbook.pdf) は全356ページで、第1〜7章・付録A/B・索引を収録しています。
- [投影版](../../output/pdf/v6.0.1/slides.pdf) は旧版の65枚と、表紙・章扉など13枚を合わせて78枚です。旧版の各スライドを1枚ずつ16:9に収めています。
- [演習ガイド](../../output/pdf/v6.0.1/exercise.pdf) は全76ページで、演習1〜7を収録しています。

## 授業で使う前に確認したい箇所

旧図の文言を本文や配布コードと照合し、違いがある箇所をまとめました。スライドは旧図の表記を残しています。実習で入力する際は `projects` 配下の完成コードに合わせてください。

| 本冊 | 投影 | 確認点 |
| --- | --- | --- |
| [本冊 38ページ](../../output/html/v6.0.1/textbook.html#page-38) | [19枚目](../../output/html/v6.0.1/slides.html#slide-p038-f05) | MVC図は `/index` から `showLoginView` に進みます。第2章の完成コードでは [IndexController](../../projects/spring_answer/spring_answer_2/src/main/java/jp/co/trainocate/answer/controller/IndexController.java) が `/index` を受け取り、ログインの最初の例は `/login` です。フォームと結果画面を使う[LoginController3](../../projects/spring_answer/spring_answer_2/src/main/java/jp/co/trainocate/answer/controller/LoginController3.java)の例は `/login3` です。 |
| [本冊 56ページ](../../output/html/v6.0.1/textbook.html#page-56) | [22枚目](../../output/html/v6.0.1/slides.html#slide-p053-f25) | 旧図は `UserForm` を受け取る例を `/login` としています。第2章の[LoginController2](../../projects/spring_answer/spring_answer_2/src/main/java/jp/co/trainocate/answer/controller/LoginController2.java)と[本冊 60ページ](../../output/html/v6.0.1/textbook.html#page-60)では `/login2` を使います。 |
| [本冊 118ページ](../../output/html/v6.0.1/textbook.html#page-118) | [36枚目](../../output/html/v6.0.1/slides.html#slide-p103-f38) | 表の最終行は `CountBy` で、同じ行のメソッド例と[第3章の完成コード](../../projects/spring_answer/spring_answer_3/src/main/java/jp/co/trainocate/answer/repository/ProductRepository.java)は小文字で始まる `countByPriceLessThan` です。表の下に「普通のSELECT文のとは」という原文も残っています。 |
| [本冊 170ページ](../../output/html/v6.0.1/textbook.html#page-170) | [45枚目](../../output/html/v6.0.1/slides.html#slide-p142-f07) | 旧図は `loginSession` に `/login3` と `findById` を使っています。[第4章の完成コード](../../projects/spring_answer/spring_answer_4/src/main/java/jp/co/trainocate/answer/controller/LoginController.java)と[本冊 172ページ](../../output/html/v6.0.1/textbook.html#page-172)では `/login2` と `findByEmpIdAndPassword` を使います。`/login3` は `loginNormal` です。 |
| [本冊 189ページ](../../output/html/v6.0.1/textbook.html#page-189) | [47枚目](../../output/html/v6.0.1/slides.html#slide-p157-f18) | `@NotNull` の型欄は「String以外の型」ですが、同じページの本文は `String` にも使えると説明しています。表の `int price` は `null` にならないため、[本冊 177ページ](../../output/html/v6.0.1/textbook.html#page-177)の `Integer empId` と比較してください。 |
| [本冊 265ページ](../../output/html/v6.0.1/textbook.html#page-265) | [65枚目](../../output/html/v6.0.1/slides.html#slide-p225-f16) | 図中の「フィール名」は、同じページの本文では「フィールド名」です。 |
| [本冊 288ページ](../../output/html/v6.0.1/textbook.html#page-288) | [70枚目](../../output/html/v6.0.1/slides.html#slide-p245-f05) | 見出しは旧図の「Bootstap」、本文は「Bootstrap」です。旧図で指定しているCDNは5.3.0、[本冊 292ページ](../../output/html/v6.0.1/textbook.html#page-292)と[配布コード](../../projects/spring_answer/spring_answer_7/src/main/resources/templates/bootstrap_setup.html)は5.3.8です。JSのコメント開始記号は旧図で `<!–`、実際のHTMLで `<!--` です。 |
| [本冊 322ページ](../../output/html/v6.0.1/textbook.html#page-322) | [74枚目](../../output/html/v6.0.1/slides.html#slide-p272-f27) | 表の「セレクトメニュー」は `form-control` です。[配布サンプル](../../projects/spring_answer/spring_answer_7/src/main/resources/templates/form_sample2.html)と[本冊 328ページ](../../output/html/v6.0.1/textbook.html#page-328)の `<select>` には `form-select` を使う例があります。 |

コードを転記するときは引用符にもご注意ください。旧図の左右の引用符（“ ”）は、JavaやHTMLに入力する際に半角の `"` に置き換えます。該当するのは[23枚目](../../output/html/v6.0.1/slides.html#slide-p057-f31)、[28枚目](../../output/html/v6.0.1/slides.html#slide-p072-f09)、[44枚目](../../output/html/v6.0.1/slides.html#slide-p136-f02)、[45枚目](../../output/html/v6.0.1/slides.html#slide-p142-f07)、[47枚目](../../output/html/v6.0.1/slides.html#slide-p157-f18)、[52枚目](../../output/html/v6.0.1/slides.html#slide-p167-f02)、[53枚目](../../output/html/v6.0.1/slides.html#slide-p170-f03)、[56枚目](../../output/html/v6.0.1/slides.html#slide-p181-f13)です。

## 演習で参照先を確認したい箇所

| 演習ガイド | 原稿の記載と参照先 |
| --- | --- |
| [演習 29ページ](../../output/html/v6.0.1/exercise.html#page-29) | 社員番号は演習では `id`、本冊のログイン例では `empId` です。赤い注意書きと[演習4の解答](../../projects/enshu_answer/enshu_answer_4/src/main/java/jp/co/trainocate/enshu/repository/EmpRepository.java)の `findByIdAndPassword` は一致しています。 |
| [演習 49ページ](../../output/html/v6.0.1/exercise.html#page-49) | 予想所要時間の「演習6.4」は登録処理ですが、[演習 55ページ](../../output/html/v6.0.1/exercise.html#page-55)の6.4は存在しない社員番号を扱うオプション問題です。登録処理は[演習 57ページ](../../output/html/v6.0.1/exercise.html#page-57)からの6.5に含まれます。所要時間の割り当てをご確認ください。 |
| [演習 58ページ](../../output/html/v6.0.1/exercise.html#page-58) | 手順bのヒントは「テキスト6.5の【作業手順①】」です。本冊でセレクトメニューにリストを表示する手順は6.3節の③、[本冊 252ページ](../../output/html/v6.0.1/textbook.html#page-252)です。[演習6のHTML](../../projects/enshu_answer/enshu_answer_6/src/main/resources/templates/emp_input.html)では `locations` と `locationId` を使います。 |
| [演習 59ページ](../../output/html/v6.0.1/exercise.html#page-59) | 手順dのヒントは「テキスト6.5の【作業手順④・⑤】」です。対応するのは6.3節の④（[本冊 254ページ](../../output/html/v6.0.1/textbook.html#page-254)）と⑤（[本冊 256ページ](../../output/html/v6.0.1/textbook.html#page-256)）です。[演習6のコントローラー](../../projects/enshu_answer/enshu_answer_6/src/main/java/jp/co/trainocate/enshu/controller/EmpController.java)では `setLocationId` を使います。 |

## 投影時に見やすさを確認したい箇所

- [本冊 86ページ](../../output/html/v6.0.1/textbook.html#page-86)・[29枚目](../../output/html/v6.0.1/slides.html#slide-p077-f13) の右下は、元のエンティティの画像を使っています。クラス名と主キーの型が赤枠の対象です。途中まで見える `@GeneratedValue` の全体は [28枚目](../../output/html/v6.0.1/slides.html#slide-p072-f09) で確認できます。
- [本冊 96ページ](../../output/html/v6.0.1/textbook.html#page-96)・[32枚目](../../output/html/v6.0.1/slides.html#slide-p085-f18) は、赤い矢印が商品名や金額を隠さないように「代入」の3本を左側に寄せました。データベースの先頭行と、リストの0番目の対応を確認してください。
- [本冊 118ページ](../../output/html/v6.0.1/textbook.html#page-118)・[36枚目](../../output/html/v6.0.1/slides.html#slide-p103-f38) と [本冊 189ページ](../../output/html/v6.0.1/textbook.html#page-189)・[47枚目](../../output/html/v6.0.1/slides.html#slide-p157-f18) は一覧表を1枚に収めています。とくに右端の使用例を、実際の投影距離で確認してください。
- [本冊 262ページ](../../output/html/v6.0.1/textbook.html#page-262)・[64枚目](../../output/html/v6.0.1/slides.html#slide-p222-f15) では、長いメソッド名とJPQLを比較する3点の元画像を掲載しています。上段の長いメソッドは[本冊 264ページ](../../output/html/v6.0.1/textbook.html#page-264)の折り返し表示でも確認できます。

## 書式と表記の確認箇所

| 項目 | ページと内容 |
| --- | --- |
| 受講条件 | [本冊 10ページ](../../output/html/v6.0.1/textbook.html#page-10)で「データベース入門」の文字間と、次の行のSQLの表記を確認できます。 |
| 本文の表記 | [本冊 117ページ](../../output/html/v6.0.1/textbook.html#page-117)の検索メソッド例は先頭の「ｆ」が全角です。入力する場合は半角の `findByNameOrPriceAndId` を使います。 |
| メソッド名の見分け方 | [本冊 111ページ](../../output/html/v6.0.1/textbook.html#page-111)の赤字のNG例と[本冊 117ページ](../../output/html/v6.0.1/textbook.html#page-117)の赤枠の画面例を確認できます。 |
| 登録処理の解説 | [本冊 127ページ](../../output/html/v6.0.1/textbook.html#page-127)に6〜7行目、8〜9行目、10行目のコードと解説をまとめています。 |
| Serviceの例え | [本冊 144ページ](../../output/html/v6.0.1/textbook.html#page-144)で構成を比較し、[本冊 145ページ](../../output/html/v6.0.1/textbook.html#page-145)でリモコンとテレビ本体の例えを続けて読めます。 |
| コードの体裁 | [本冊 173ページ](../../output/html/v6.0.1/textbook.html#page-173)と[本冊 188ページ](../../output/html/v6.0.1/textbook.html#page-188)で、ファイル名、行番号、コメントと構文の色を確認できます。 |
| 演習の赤字 | [演習 24ページ](../../output/html/v6.0.1/exercise.html#page-24)と[演習 31ページ](../../output/html/v6.0.1/exercise.html#page-31)に、先頭の記号まで赤くした注意書きがあります。 |
| 演習のヒント | [演習 51ページ](../../output/html/v6.0.1/exercise.html#page-51)と[演習 58ページ](../../output/html/v6.0.1/exercise.html#page-58)では手順a〜cと各ヒントが同じページに収まっています。 |

## 冊子のページ数と白紙の位置

| 版 | 本冊 | 演習ガイド | 計 |
| --- | ---: | ---: | ---: |
| 旧組版（`flow.pdf`） | 352 | 78 | 430 |
| 初回の移行版（`d92f6d1`） | 318 | 72 | 390 |
| 全章反映後 | 356 | 76 | 432 |

初回の移行で減った40ページの内訳は本冊34ページと演習6ページです。16:9の図は同じ幅で高さが低くなります。演習でも段落間隔や改ページの変化がありました。今回は元の段落の間隔とコードの枠を復元し、見出しやヒントを説明から切り離さないように改ページしています。

両面印刷用に、本冊の6・158・280・342ページ、演習の46ページは白紙です。本冊の14・32・70・160・196・226・282ページは章扉の裏で、章名とページ番号だけを載せています。

## 旧版65枚と本冊の対応

旧版の欄は、移行元の本文PDF（全296ページ）のページ番号です。

| 旧版 | 見出し | 投影 | 本冊 |
| ---: | --- | ---: | ---: |
| 9 | コースの目標 | [4枚目](../../output/html/v6.0.1/slides.html#slide-p009-f01) | [本冊 8ページ](../../output/html/v6.0.1/textbook.html#page-8) |
| 10 | コースの概要 | [5枚目](../../output/html/v6.0.1/slides.html#slide-p010-f02) | [本冊 9ページ](../../output/html/v6.0.1/textbook.html#page-9) |
| 11 | コースの位置付け | [6枚目](../../output/html/v6.0.1/slides.html#slide-p011-f03) | [本冊 10ページ](../../output/html/v6.0.1/textbook.html#page-10) |
| 17 | 章の概要 | [9枚目](../../output/html/v6.0.1/slides.html#slide-p017-f01) | [本冊 15ページ](../../output/html/v6.0.1/textbook.html#page-15) |
| 18 | フレームワークとは | [10枚目](../../output/html/v6.0.1/slides.html#slide-p018-f02) | [本冊 16ページ](../../output/html/v6.0.1/textbook.html#page-16) |
| 19 | Spring Framework | [11枚目](../../output/html/v6.0.1/slides.html#slide-p019-f03) | [本冊 18ページ](../../output/html/v6.0.1/textbook.html#page-18) |
| 21 | Spring Bootとは | [12枚目](../../output/html/v6.0.1/slides.html#slide-p021-f04) | [本冊 20ページ](../../output/html/v6.0.1/textbook.html#page-20) |
| 24 | Mavenでライブラリ管理 | [13枚目](../../output/html/v6.0.1/slides.html#slide-p024-f07) | [本冊 24ページ](../../output/html/v6.0.1/textbook.html#page-24) |
| 29 | 章のまとめ | [14枚目](../../output/html/v6.0.1/slides.html#slide-p029-f15) | [本冊 30ページ](../../output/html/v6.0.1/textbook.html#page-30) |
| 33 | 章の概要 | [16枚目](../../output/html/v6.0.1/slides.html#slide-p033-f01) | [本冊 33ページ](../../output/html/v6.0.1/textbook.html#page-33) |
| 34 | Webアプリケーション概要 | [17枚目](../../output/html/v6.0.1/slides.html#slide-p034-f02) | [本冊 34ページ](../../output/html/v6.0.1/textbook.html#page-34) |
| 36 | 【参考】サーブレットについて | [18枚目](../../output/html/v6.0.1/slides.html#slide-p036-f03) | [本冊 36ページ](../../output/html/v6.0.1/textbook.html#page-36) |
| 38 | MVCパターンとSpringアプリケーションの流れ | [19枚目](../../output/html/v6.0.1/slides.html#slide-p038-f05) | [本冊 38ページ](../../output/html/v6.0.1/textbook.html#page-38) |
| 39 | Controllerの基本 | [20枚目](../../output/html/v6.0.1/slides.html#slide-p039-f06) | [本冊 39ページ](../../output/html/v6.0.1/textbook.html#page-39) |
| 47 | データ送信とパラメータの取得 | [21枚目](../../output/html/v6.0.1/slides.html#slide-p047-f20) | [本冊 49ページ](../../output/html/v6.0.1/textbook.html#page-49) |
| 53 | Formクラスでパラメータ取得 | [22枚目](../../output/html/v6.0.1/slides.html#slide-p053-f25) | [本冊 56ページ](../../output/html/v6.0.1/textbook.html#page-56) |
| 57 | ControllerからViewへのデータ処理 | [23枚目](../../output/html/v6.0.1/slides.html#slide-p057-f31) | [本冊 62ページ](../../output/html/v6.0.1/textbook.html#page-62) |
| 62 | 章のまとめ | [24枚目](../../output/html/v6.0.1/slides.html#slide-p062-f33) | [本冊 68ページ](../../output/html/v6.0.1/textbook.html#page-68) |
| 65 | 章の概要 | [26枚目](../../output/html/v6.0.1/slides.html#slide-p065-f01) | [本冊 71ページ](../../output/html/v6.0.1/textbook.html#page-71) |
| 66 | Spring Data JPAの利用 | [27枚目](../../output/html/v6.0.1/slides.html#slide-p066-f02) | [本冊 72ページ](../../output/html/v6.0.1/textbook.html#page-72) |
| 72 | エンティティの定義 | [28枚目](../../output/html/v6.0.1/slides.html#slide-p072-f09) | [本冊 80ページ](../../output/html/v6.0.1/textbook.html#page-80) |
| 77 | リポジトリの定義 | [29枚目](../../output/html/v6.0.1/slides.html#slide-p077-f13) | [本冊 86ページ](../../output/html/v6.0.1/textbook.html#page-86) |
| 79 | 依存性の注入 | [30枚目](../../output/html/v6.0.1/slides.html#slide-p079-f15) | [本冊 89ページ](../../output/html/v6.0.1/textbook.html#page-89) |
| 82 | 【参考】既存の全件検索方法 | [31枚目](../../output/html/v6.0.1/slides.html#slide-p082-f17) | [本冊 93ページ](../../output/html/v6.0.1/textbook.html#page-93) |
| 85 | findAllメソッドで全件検索 | [32枚目](../../output/html/v6.0.1/slides.html#slide-p085-f18) | [本冊 96ページ](../../output/html/v6.0.1/textbook.html#page-96) |
| 90 | 主キーによる条件検索(findById) | [33枚目](../../output/html/v6.0.1/slides.html#slide-p090-f23) | [本冊 102ページ](../../output/html/v6.0.1/textbook.html#page-102) |
| 95 | その他の列による条件検索 | [34枚目](../../output/html/v6.0.1/slides.html#slide-p095-f30) | [本冊 109ページ](../../output/html/v6.0.1/textbook.html#page-109) |
| 99 | 複数の列による条件検索 | [35枚目](../../output/html/v6.0.1/slides.html#slide-p099-f34) | [本冊 114ページ](../../output/html/v6.0.1/textbook.html#page-114) |
| 103 | その他の条件検索 | [36枚目](../../output/html/v6.0.1/slides.html#slide-p103-f38) | [本冊 118ページ](../../output/html/v6.0.1/textbook.html#page-118) |
| 105 | 登録処理 | [37枚目](../../output/html/v6.0.1/slides.html#slide-p105-f39) | [本冊 120ページ](../../output/html/v6.0.1/textbook.html#page-120) |
| 114 | 更新処理 | [38枚目](../../output/html/v6.0.1/slides.html#slide-p114-f51) | [本冊 132ページ](../../output/html/v6.0.1/textbook.html#page-132) |
| 122 | 削除処理 | [39枚目](../../output/html/v6.0.1/slides.html#slide-p122-f59) | [本冊 140ページ](../../output/html/v6.0.1/textbook.html#page-140) |
| 125 | 【参考】 Serviceクラスでビジネスロジックを分離 | [40枚目](../../output/html/v6.0.1/slides.html#slide-p125-f64) | [本冊 144ページ](../../output/html/v6.0.1/textbook.html#page-144) |
| 132 | 章のまとめ | [41枚目](../../output/html/v6.0.1/slides.html#slide-p132-f69) | [本冊 157ページ](../../output/html/v6.0.1/textbook.html#page-157) |
| 135 | 章の概要 | [43枚目](../../output/html/v6.0.1/slides.html#slide-p135-f01) | [本冊 161ページ](../../output/html/v6.0.1/textbook.html#page-161) |
| 136 | 基本的なログイン機能の実装 | [44枚目](../../output/html/v6.0.1/slides.html#slide-p136-f02) | [本冊 162ページ](../../output/html/v6.0.1/textbook.html#page-162) |
| 142 | セッションによるユーザ情報の保持 | [45枚目](../../output/html/v6.0.1/slides.html#slide-p142-f07) | [本冊 170ページ](../../output/html/v6.0.1/textbook.html#page-170) |
| 148 | ログイン時の入力チェック | [46枚目](../../output/html/v6.0.1/slides.html#slide-p148-f12) | [本冊 177ページ](../../output/html/v6.0.1/textbook.html#page-177) |
| 157 | 【参考】その他のValidationアノテーション | [47枚目](../../output/html/v6.0.1/slides.html#slide-p157-f18) | [本冊 189ページ](../../output/html/v6.0.1/textbook.html#page-189) |
| 159 | 【参考】メッセージのカスタマイズ | [48枚目](../../output/html/v6.0.1/slides.html#slide-p159-f19) | [本冊 190ページ](../../output/html/v6.0.1/textbook.html#page-190) |
| 162 | 章のまとめ | [49枚目](../../output/html/v6.0.1/slides.html#slide-p162-f25) | [本冊 194ページ](../../output/html/v6.0.1/textbook.html#page-194) |
| 166 | 章の概要 | [51枚目](../../output/html/v6.0.1/slides.html#slide-p166-f01) | [本冊 197ページ](../../output/html/v6.0.1/textbook.html#page-197) |
| 167 | Thymeleafの基本構文 | [52枚目](../../output/html/v6.0.1/slides.html#slide-p167-f02) | [本冊 198ページ](../../output/html/v6.0.1/textbook.html#page-198) |
| 170 | 動的にイメージとリンク生成(th:attr) | [53枚目](../../output/html/v6.0.1/slides.html#slide-p170-f03) | [本冊 201ページ](../../output/html/v6.0.1/textbook.html#page-201) |
| 175 | 条件式による表示制御(th:if) | [54枚目](../../output/html/v6.0.1/slides.html#slide-p175-f09) | [本冊 207ページ](../../output/html/v6.0.1/textbook.html#page-207) |
| 178 | CSSとJavaScriptの適用 | [55枚目](../../output/html/v6.0.1/slides.html#slide-p178-f10) | [本冊 210ページ](../../output/html/v6.0.1/textbook.html#page-210) |
| 181 | レイアウト機能 | [56枚目](../../output/html/v6.0.1/slides.html#slide-p181-f13) | [本冊 213ページ](../../output/html/v6.0.1/textbook.html#page-213) |
| 190 | 章のまとめ | [57枚目](../../output/html/v6.0.1/slides.html#slide-p190-f19) | [本冊 224ページ](../../output/html/v6.0.1/textbook.html#page-224) |
| 194 | 章の概要 | [59枚目](../../output/html/v6.0.1/slides.html#slide-p194-f01) | [本冊 227ページ](../../output/html/v6.0.1/textbook.html#page-227) |
| 195 | 外部参照を持つエンティティの定義 | [60枚目](../../output/html/v6.0.1/slides.html#slide-p195-f02) | [本冊 228ページ](../../output/html/v6.0.1/textbook.html#page-228) |
| 203 | 外部参照を用いた検索 | [61枚目](../../output/html/v6.0.1/slides.html#slide-p203-f04) | [本冊 237ページ](../../output/html/v6.0.1/textbook.html#page-237) |
| 208 | 【参考】 検索結果のエラーハンドリング | [62枚目](../../output/html/v6.0.1/slides.html#slide-p208-f06) | [本冊 243ページ](../../output/html/v6.0.1/textbook.html#page-243) |
| 213 | 外部参照付きのデータ登録 | [63枚目](../../output/html/v6.0.1/slides.html#slide-p213-f10) | [本冊 248ページ](../../output/html/v6.0.1/textbook.html#page-248) |
| 222 | 複雑なSQL文の操作方法 | [64枚目](../../output/html/v6.0.1/slides.html#slide-p222-f15) | [本冊 262ページ](../../output/html/v6.0.1/textbook.html#page-262) |
| 225 | JPQLの基本構文 | [65枚目](../../output/html/v6.0.1/slides.html#slide-p225-f16) | [本冊 265ページ](../../output/html/v6.0.1/textbook.html#page-265) |
| 236 | 章のまとめ | [66枚目](../../output/html/v6.0.1/slides.html#slide-p236-f19) | [本冊 279ページ](../../output/html/v6.0.1/textbook.html#page-279) |
| 240 | 章の概要 | [68枚目](../../output/html/v6.0.1/slides.html#slide-p240-f01) | [本冊 283ページ](../../output/html/v6.0.1/textbook.html#page-283) |
| 241 | Bootstrapとは | [69枚目](../../output/html/v6.0.1/slides.html#slide-p241-f02) | [本冊 284ページ](../../output/html/v6.0.1/textbook.html#page-284) |
| 245 | Bootstapの導入方法 | [70枚目](../../output/html/v6.0.1/slides.html#slide-p245-f05) | [本冊 288ページ](../../output/html/v6.0.1/textbook.html#page-288) |
| 250 | Bootstrapを使ったスタイルの適用 | [71枚目](../../output/html/v6.0.1/slides.html#slide-p250-f08) | [本冊 294ページ](../../output/html/v6.0.1/textbook.html#page-294) |
| 262 | テーブル | [72枚目](../../output/html/v6.0.1/slides.html#slide-p262-f20) | [本冊 309ページ](../../output/html/v6.0.1/textbook.html#page-309) |
| 265 | グリッドシステムを使ったレスポンシブデザイン | [73枚目](../../output/html/v6.0.1/slides.html#slide-p265-f22) | [本冊 312ページ](../../output/html/v6.0.1/textbook.html#page-312) |
| 272 | フォーム | [74枚目](../../output/html/v6.0.1/slides.html#slide-p272-f27) | [本冊 322ページ](../../output/html/v6.0.1/textbook.html#page-322) |
| 280 | 章のまとめ | [75枚目](../../output/html/v6.0.1/slides.html#slide-p280-f34) | [本冊 332ページ](../../output/html/v6.0.1/textbook.html#page-332) |
| 286 | 【参考】 Spring Initializrで新規プロジェクト作成 | [76枚目](../../output/html/v6.0.1/slides.html#slide-p286-f08) | [本冊 338ページ](../../output/html/v6.0.1/textbook.html#page-338) |
