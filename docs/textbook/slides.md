## コースの目標 {#p009-f01}

- Spring Bootの基本概念を説明できる
- MVCパターンに基づいたWebアプリケーションの作成ができる
- Spring Data JPAを用いて、SQLを使わずに[データベースの操作ができる]{.term}
- Validationライブラリを用いて、入力チェック機能が実装できる
- Thymeleafのタグを用いて、動的なページテンプレートが作成できる

## コースの概要 {#p010-f02}

::: plain
- 第1章　Spring Bootと開発環境の概要
- 第2章　Spring Web アプリケーション
- 第3章　Spring Data JPA
- 第4章　セッションと入力チェック
- 第5章　ThymeleafとWebページデザイン
- 第6章 【参考】外部参照と複雑なSQL操作
- 第7章 【参考】Bootstrap
- 付録A：環境構築手順
- 付録B：よく起きるエラーまとめ
:::

## コースの位置付け {#p011-f03}

::: course-path
Javaによるデータ構造とアルゴリズム

Javaによるオブジェクト指向プログラミング

Javaシステムプログラミング ～ストリーム,コレクションなど～

Javaデータベースプログラミング

サーブレット&JSPプログラミング

Spring Boot 入門\
～サーブレット&JSPからステップアップ～
:::

## テキストの構成 {#structure}

- 章扉(章の目標)
- 章の概要
- 本文
- 章のまとめ

## 章の概要 {#p017-f01}

1. フレームワークとは
2. Spring Framework
3. Spring Bootとは
4. Mavenでライブラリ管理

## フレームワークとは {#p018-f02}

- システム開発を[効率化]{.red}するツール
- フレームワークの利点：複雑な作業を簡単に実装
- 注意点：[フレームワークのルール]{.red}に慣れることが重要

:::: framework
::: features
### Webアプリケーションの共通機能

- 画面遷移
- JDBC API
- ユーザリクエストの受け取り
- JDBC API
- データの一時的保持
:::

::: approaches
### 既存の実装方法

![Servlets & Jsp](slide-assets/p018-f02-image6.png) 手動

### フレームワーク

![Spring Framework](slide-assets/p018-f02-image7.png) 自動
:::
::::

## Spring Framework {#p019-f03}

![Spring](slide-assets/p019-f03-image6.png)

- 現在、特に採用されている\
  Java Webアプリケーション開発用フレームワーク
    - [DI（依存性注入）]{.red}\
      必要な部品を直接呼ばず、倉庫にある「リモコン」を渡す仕組み\
      よく使う機能を簡単に呼び出せ、プログラムの柔軟性と再利用性が向上
    - MVCモデルのサポート\
      画面表示(View)・データ処理(Model)・制御(Controller)の\
      役割を分離し、保守性の高い設計が可能
    - ライブラリの統合\
      データベースアクセスや画面テンプレートなど、\
      様々な外部ツールを簡単に組み合わせて利用可能

## Spring Bootとは {#p021-f04}

![Spring Boot](slide-assets/p021-f04-image6.png)

■ Spring Frameworkの弱点を解決してくれるツール

■ Spring Frameworkの弱点

1. 初期環境構築が難しい
2. Beanの設定は手動

- [Spring Bootのメリット]{.red}
    - 初期設定が自動化され、[迅速に環境構築]{.red}ができる
    - 環境構築時に必要な[最適なライブラリをバージョンまで合わせて自動選択してくれる]{.red}
    - 殆どの[Beanの設定を自動化]{.red}
    - → 本コースでは、 Spring Boot を使用

## Mavenでライブラリ管理 {#p024-f07}

- 従来のライブラリ管理

・手動で.jarファイルをダウンロード、コピー、登録

・ライブラリ間の参照関係やバージョン管理が複雑

- Mavenの利点

・プロジェクト[設定ファイル(pom.xml)にライブラリを記述するだけ]{.red}

・自動的にライブラリのダウンロード、参照関係を管理

・開発効率の向上とプロジェクト共有の簡素化

※Mavenの他に、「Gradle」というツールもある

## 章のまとめ {#p029-f15}

1. フレームワークとは
2. Spring Framework
3. Spring Bootとは
4. Mavenでライブラリ管理

## 章の概要 {#p033-f01}

1. Webアプリケーションの概要
2. Controllerの基本
3. リクエストパラメータの取得
4. Formクラスでリクエストパラメータの取得
5. ControllerからViewへのデータ処理

## Webアプリケーション概要 {#p034-f02}

- インターネットやイントラネットなどのネットワークを介して使用する\
  アプリケーションソフトウェア
- ブラウザが[リクエスト]{.red}を送ると、Webアプリケーションサーバが処理して、\
  Webページを返す([レスポンス]{.cyan})を繰り返している

:::: network
::: client
[URL]{.pink} http://www.example.com/index.html

![ブラウザの表示例](slide-assets/p034-f02-image11.png)

[ユーザ(ブラウザ)]{.pink}

![パソコンを操作する人](slide-assets/p034-f02-image8.png)
:::

::: request
[`<リクエスト>`]{.red .bold}\
[リンクやボタンのクリック&URL入力]{.red}
:::

::: transport
[HTTP]{.pink}
:::

::: response
[`<レスポンス>`]{.cyan .bold}
:::

::: server
[Webアプリケーション]{.pink}\
[サーバー(Spring)]{.pink}

![Webサーバー](slide-assets/p034-f02-image9.png) ![ネットワーク](slide-assets/p034-f02-image10.png)
:::

::: webpage
![服](slide-assets/p034-f02-image7.png) ![靴](slide-assets/p034-f02-image6.png)

[ページを生成して、\
ブラウザへ返す]{.cyan}
:::
::::

## 【参考】サーブレットについて {#p036-f03}

- [サーブレット]{.bold}\
  JavaのWeb開発でリクエスト受け取りとレスポンス送信を担当
- [形]{.bold}\
  普通のJavaクラスに、Web関連のクラスを多数継承した形
- [課題]{.bold}\
  Web関連機能を実装するためのコードの量が多く、冗長
- [Springでは？]{.bold}\
  [サーブレットに代わりControllerクラスを採用]{.red}。効率的な実装が可能

## MVCパターンとSpringアプリケーションの流れ {#p038-f05}

- アプリケーションを3つの役割に分割する実装方法
    - [モデル（Model）]{.role}： データベース処理などのビジネスロジック
    - [ビュー（View）]{.role}： 表示処理(HTML)
    - [コントローラー（Controller）]{.role}： 入力の受信と制御

::: mvc
[①ブラウザから\
“/index”を呼ぶ]{.request} ![ブラウザ](slide-assets/p038-f05-browser.svg)

[②コントローラー\
showLoginViewメソッド]{.controller}

[GET]{.http} [③初期画面（View）\
login_input.html]{.view}

[④データ送信\
（リクエスト）]{.send} [POST]{.http}

[⑤コントローラー\
doLoginメソッド]{.controller}

[⑥データ渡し]{.pass} [モデル\
UserForm]{.model} [⑦結果取得]{.receive}

[⑧送信データ格納後\
画面遷移]{.move}

[⑨結果画面（View）\
login_success.html]{.view}
:::

## Controllerの基本 {#p039-f06}

::: snippet
[@Controller]{.red}\
`public class IndexController {`\
[@[GetMapping("/index")]{.red}]{.indent}\
[`public String index() {`]{.indent}\
[[return "index";]{.red}]{.nested}
:::

- Controllerクラス\
  ・サーブレットのように、ユーザーからのリクエストを\
  受け取り、適切なレスポンスを生成するクラス
- Controllerクラスの基本構文\
  [・クラス名に@Controller アノテーションをつける]{.red}\
  [・メソッド名に@GetMappingをつけて、URLとクラスのメソッドを関連付ける。]{.red}\
  [・returnには、表示したいhtmlファイル名を記載]{.red}
- ビューの作成\
  ・Thymeleafというテンプレートエンジンを利用する

## データ送信とパラメータの取得 {#p047-f20}

::: snippet
@[GetMapping]{.red}("[/login]{.red}")\
[`public String showLoginView() {`]{.indent}\
@[PostMapping]{.red}("[/login]{.red}")\
[public String doLogin([int id, String password]{.red}`) {`]{.indent}
:::

- Spring環境でのWebページ表示\
  ・直接HTMLファイルを開かず、[Controllerのメソッドを経由するが一般的]{.red}
- メソッドの使い分け\
  ・GETリクエスト: ページ表示用\
  ・POSTリクエスト: ユーザー入力データの送信処理用\
  ・[@GetMapping と @PostMapping で同一URLに対して別々の処理ができる]{.red}
- パラメータの受け取り\
  ・[メソッドの仮引数にname属性を一致させる]{.red}ことで、\
  送信されたパラメータの自動取得が可能

## Formクラスでパラメータ取得 {#p053-f25}

::: {.snippet .form}
public class [UserForm]{.red} `{`\
[private int id;]{.indent}\
[private String password;]{.indent}\
[[//～～Getter&Setterメソッド～～]{.green}]{.indent}
:::

- Formクラスの定義\
  ・[複数のデータを扱う際]{.red .u}は、Formクラスを定義する\
  ・Viewのname属性値と、フィールド名を一致させる\
  ・Getter&Setterメソッドを生成する

::: snippet
@PostMapping("/login")\
[public String doLogin([UserForm userForm)]{.red} `{`]{.indent}\
[System.out.println([userForm.getId()]{.red});]{.nested}\
[System.out.println([userForm.getPassword()]{.red});]{.nested}
:::

- リクエストパラメータを、Formオブジェクトで受け取れる\
  [各フィールドに自動的にデータがセット]{.red .u}される

## ControllerからViewへのデータ処理 {#p057-f31}

::: snippet
public String doLogin(UserForm userForm, [Model model]{.red}`) {`\
[[model.addAttribute(]{.red}["user"]{.blue}[, userForm);]{.red}]{.indent}\
[`return "login_success";`]{.indent}
:::

- Modelオブジェクト\
  ・Controllerメソッドの仮引数にオブジェクトを指定\
  [→ オブジェクトを生成しなくても使える]{.indent}\
  [・model.addAttribute(]{.red .bold}[“「キー名」”]{.blue .bold} [, 「格納したい変数」)]{.red .bold}\
  [→　Viewへ送信するデータを一時的に格納]{.indent}

::: {.snippet .output}
`社員番号　：<span` [`th:text = "${`]{.red}[user]{.blue}[`.id}"`]{.red}`></span><br>`\
`パスワード：<span` [`th:text = "${`]{.red}[user]{.blue}[`.password}"`]{.red}`></span>`
:::

- Thymeleafの変数式\
  ・Thymeleaf固有の属性を使い、HTMLの動的出力ができる\
  [・]{.red .bold}[th:text=“${ 「]{.red .bold .u}[キー名]{.blue .bold .u}[.フィールド名」 }”]{.red .bold .u}\
  [→　Controllerで追加したmodelのデータを取得して表示できる]{.indent}

## 章のまとめ {#p062-f33}

1. Webアプリケーションの概要
2. Controllerの基本
3. リクエストパラメータの取得
4. Formクラスでリクエストパラメータの取得
5. ControllerからViewへのデータ処理

## 章の概要 {#p065-f01}

1. Spring Data JPAの利用
2. エンティティの定義
3. リポジトリの定義
4. 全件検索
5. 条件検索
6. 登録処理
7. 更新処理
8. 削除処理
9. 【参考】Serviceクラスでビジネスロジックを分離

## Spring Data JPAの利用 {#p066-f02}

- データベースのテーブルをJavaのオブジェクトに変換
- SQLを直接記述しなくても、データベースを操作可能
- 「Spring Data JPA」のライブラリが必要
- `接続設定は、[application.properties]ファイルに記載`

::: {.snippet .settings}
`# MySQLのデータベース接続設定`\
spring.datasource.url=jdbc:mysql://「ホスト名」/「DB名」\
spring.datasource.username=「DBユーザ名」\
spring.datasource.password=「DBパスワード」
:::

## エンティティの定義 {#p072-f09}

- テーブルの定義を、Javaで再現したクラス

::: data-grid
| 物理名称 | データ型 | 桁数 | 制約 |
|---|---|---|---|
| id | INT | - | PRIMARY KEY `AUTO_INCREMENT` |
| name | VARCHAR | 30 | NOT NULL |
| price | INT | - | NOT NULL |
:::

::: snippet
[@Data]{.annotation}\
[@Entity]{.annotation}\
[@Table]{.annotation} (name = [“product”]{.string} )\
[public]{.keyword} [class]{.keyword} `Product {`\
[[@Id]{.annotation}]{.indent}\
[[@GeneratedValue]{.annotation} (strategy = GenerationType.[IDENTITY]{.field} )]{.indent}\
[[private]{.keyword} [Integer]{.keyword .focus} [id]{.field};]{.indent}\
[[@Column]{.annotation} ( length = 30, nullable = [false]{.keyword} )]{.indent}\
[[private]{.keyword} String [name]{.field};]{.indent}\
[[@Column]{.annotation} ( nullable = [false]{.keyword} )]{.indent}\
[[private]{.keyword} [Integer]{.keyword .focus} [price]{.field};]{.indent}
:::

## リポジトリの定義 {#p077-f13}

- データベースとのやり取りを抽象化できるインタフェース(リモコン)
- JpaRepositoryを継承し、[裏で自動実装されるメソッドを呼び出す]{.red}ことで簡単にデータベースの操作ができる

:::: repo-type
### [リポジトリ]{.bold}

::: snippet
[import]{.keyword} org.springframework.data.jpa.repository.JpaRepository;\
[import]{.keyword} jp.co.trainocate.answer.entity.Product;\
[public]{.keyword} [interface]{.keyword} ProductRepository [extends]{.red}\
[[`JpaRepository<`[Product]{.product}, [Integer]{.primary}`>{`]{.red}]{.indent}\
`}`
:::
::::

::: entity-type
### [エンティティ]{.bold}

![エンティティのクラス名](slide-assets/p077-f13-image7.png)

![主キーの型](slide-assets/p077-f13-image6.png)
:::

`JpaRepository<>内の`\
第1引数:作成済みの[エンティティ名]{.red}\
第2引数:エンティティの[主キー列に対応するフィールドの型]{.red}

## 依存性の注入 {#p079-f15}

- DIコンテナの中に登録されている部品(クラス・インタフェースのインスタンス)を、繋げること\
  [→ 外部の倉庫にあったリモコンを、クラスに持たせる感覚]{.red}
- Newでインスタンスの生成が不要となり、より簡単にメソッドを利用可能
- [部品との直接的な繋がりがなくなるため、仕様変更に強くなる]{.red}(リモコンを経由するため)
- フィールド宣言後、@Autowiredアノテーションを付ける

::: {.snippet .wiring}
@Controller\
`public class ProductController {`\
[[@Autowired]{.red}]{.indent}\
[[ProductRepository prodRepo;]{.red}]{.indent}
:::

## 【参考】既存の全件検索方法 {#p082-f17}

- DAOクラスを作成し、DB処理ごとのメソッドを作成
    - 全件検索をするだけでも、冗長なコードが強制

::: {.snippet .dao}
`public class ProductDAO {`\
[`public List<ProductBean>` [findByProductList()]{.red}`{`]{.indent}\
[[～～～とても長いソースコード～～～～]{.cyan}]{.indent}\
`}`
:::

- サーブレットからは、以下の手順が必要

::: snippet
①　ProductDAO dao = new ProductDAO();\
`②　List<ProductBean> list =` [dao.findByProductList();]{.red .u}\
③　request.setAttribute("list", list);
:::

::: callout
①　DAOクラスのオブジェクトを生成\
②　DAOクラスの[データベース操作用のメソッド]{.bold}を実行し、データを取得\
③　取得したデータを、スコープに格納
:::

## findAllメソッドで全件検索 {#p085-f18}

- リポジトリが継承したJpaRepositoryに定義済みなので、作成不要。
- [1行のデータをエンティティに代入し、リストにまとめた「データリスト」を戻す]{.red .bold .u}

:::: source-data
::: records
| id | name | price |
|---|---|---|
| [1]{.key} | [スマートテレビ]{.name} | [30000]{.price} |
| 2 | ゲーミングモニター | 20000 |
| 3 | ノートパソコン | 50000 |
:::

::: db
データベース

Product\
テーブル
:::
::::

:::: entities
::: entity
[エンティティのオブジェクト]{.bold}

id = [1]{.key}\
name = [スマートテレビ]{.name}\
price = [30000]{.price}

0

[代入]{.transfer} [代入]{.transfer} [代入]{.transfer}
:::

::: entity
[エンティティのオブジェクト]{.bold}

id = 2\
name = ゲーミングモニター\
price = 20000

1
:::

::: entity
[エンティティのオブジェクト]{.bold}

id = 3\
name = ノートパソコン\
price = 50000

2
:::

[List]{.bold}
::::

[findAll()メソッドの戻り値]{.red .bold}

## 主キーによる条件検索(findById) {#p090-f23}

- リポジトリが継承したJpaRepositoryに定義済みなので、作成不要
- `「SELECT * FROM product WHERE id = ?」 のSQL文の結果を取得`
- [findById(「主キーの入力値」).orElse(null);]{.red .bold .u}
    - findByIdの戻り値は、Optionalという特殊な型なので、.orElse(null)を必ず付ける。
- [主キー検索結果を、エンティティの形で取得可能]{.red .bold .u}

::: snippet
[@GetMapping]{.annotation}(["/findById"]{.string})\
[public]{.keyword} String showProductById([int]{.keyword} [id]{.variable .focus .argument}, Model [model]{.variable}`) {`\
[Product [product]{.variable} = [prodRepo]{.field}.findById([id]{.variable .focus .chosen}).orElse (null);]{.indent}\
[[model]{.variable}.addAttribute(["product"]{.string}, [product]{.variable});]{.indent}\
[[return]{.keyword .u} ["product/detail"]{.string};]{.indent}\
`}`
:::

::: {.callout .parameter}
[入力値が「1」なら?]{.bold}
:::

::: records
| id | name | price |
|---|---|---|
| 1 | スマートテレビ | 30000 |
| 2 | ゲーミングモニター | 20000 |
| 3 | ノートパソコン | 50000 |
:::

::: {.callout .match}
[このデータを取得できる]{.bold}
:::

## その他の列による条件検索 {#p095-f30}

- 主キー以外の列検索は、リポジトリに別途定義する
- [`findBy[検索したい列名] (検索する値)`]{.red}のルール通り命名すれば、\
  [裏で「SELECT * FROM テーブル名 WHERE [列名 = ?]{.red}」処理が自動生成]{.sql}

::: repository
[public interface]{.keyword} ProductRepository [extends]{.keyword} `JpaRepository<Product, Integer>{`\
[`List<Product> findByPrice(Integer` [price]{.variable});]{.definition}\
}
:::

- ただ実行するだけで、列検索の結果を簡単に取得できる

::: handler
`@GetMapping(`["/findByPrice"]{.string})\
[public]{.keyword} String showProductListByPrice([int]{.keyword} [price]{.variable}, Model [model]{.variable}) {\
[`List<Product>` [list]{.variable} = [[prodRepo]{.field}.findByPrice([price]{.variable});]{.invocation}]{.indent}\
[[model]{.variable}.addAttribute(["products"]{.string}, [list]{.variable});]{.indent}\
[[return]{.keyword} ["product/list"]{.string};]{.indent}\
}
:::

::: price-search
![商品価格検索](slide-assets/p095-f30-image6.png)

![検索結果](slide-assets/p095-f30-image7.png)
:::

## 複数の列による条件検索 {#p099-f34}

- AND、OR、NOTなどの演算子を使ったSQL処理もメソッドで定義できる
- [`findBy[列名1]And[列名2](検索する値)`]{.red .bold}のルール通り命名すれば、\
  [`裏で「SELECT * FROM テーブル名 WHERE`]{.u} [列名 = ?　And 列名 = ?]{.red .bold .u}[」]{.u}\
  [処理をするメソッドが自動生成]{.u}

::: {.snippet .repository}
[public]{.keyword} [interface]{.keyword} ProductRepository [extends]{.keyword} `JpaRepository<Product, Integer>{`\
[[`List<Product> findByNameAndPrice(String name, Integer` [price]{.variable});]{.focus}]{.indent}\
`}`
:::

- ただ実行するだけで、And検索の結果を簡単に取得できる

::: {.snippet .handler}
[@GetMapping]{.annotation}(["/findByNameAndPrice"]{.string})\
[public]{.keyword} String showProductListByNameAndPrice(\
[String [name]{.variable}, [int]{.keyword} [price]{.variable}, Model [model]{.variable}`) {`]{.indent}\
[`List<Product>` [list]{.variable} = [[prodRepo]{.field}.findByNameAndPrice([name]{.variable}, [price]{.variable});]{.focus}]{.indent}\
[[model]{.variable}.addAttribute(["products"]{.string}, [list]{.variable});]{.indent}\
[[return]{.keyword .u} ["product/list"]{.string};]{.indent}
:::

::: price-search
![商品名と価格を指定する検索画面](slide-assets/p099-f34-image7.png)

![検索結果](slide-assets/p099-f34-image6.png)
:::

## その他の条件検索 {#p103-f38}

| キーワード | 記述形式 | SQLでの機能 | メソッド定義の例 |
|---|---|---|---|
| Or | `findBy[フィールド名1]Or` `[フィールド名2]` | 論理演算子「OR」 | `List<Product>` `findByIdOrPrice(int id, int price);` |
| Like | `findBy[フィールド名]Like　又は` `findBy[フィールド名]Containing` | 述語「LIKE」 | `List<Product>` `findByNameContaining(String name);` |
| IsNull | `findBy[フィールド名]IsNull` | 演算子[「IS NULL」]{.line} | `List<Product>` `findByPriceIsNull();` |
| IsNotNull | `findBy[フィールド名]IsNotNull` | 演算子[「IS NOT NULL」]{.line} | `List<Product>` `findByPriceIsNotNull();` |
| OrderBy | `findBy[検索対象のフィールド名]` `OrderBy[整列の基準となるフィールド名]` `ASC or DESC` | ORDER BY 句 | `List<Product>` `findByNameOrderByPriceDesc` `(String name);` |
| GreaterThan | `findBy[フィールド名]GreaterThan` | 演算子「>」 | `List<Product>` `findByPriceGreaterThan(int price);` |
| LessThan | `findBy[フィールド名]LessThan` | 演算子「<」 | `List<Product>` `findByPriceLessThan(int price);` |
| Between | `findBy[フィールド名]Between` | 演算子[「BETWEEN」]{.line} | `List<Product>` `findByPriceBetween(int start, int end);` |
| **Count** | `countBy[フィールド名][条件]` | 集合関数COUNT | `int countByPriceLessThan(int price);` |

## 登録処理 {#p105-f39}

- saveメソッドを実行すると、Insertできる
    - 新規データ1行分は、エンティティのインスタンスを生成して再現する

::: insert
![商品データをエンティティに代入](slide-assets/p105-f39-image6.png)
:::

::: steps
- saveメソッドを実行する前に、[エンティティへ入力データの格納が必須]{.red}
- [登録処理後の新規データを、saveメソッドの戻り値として取得可能]{.red}
:::

::: snippet
[@PostMapping]{.annotation}(["/insert"]{.string})\
[public]{.keyword} String insertProduct(ProductForm [productForm]{.variable}, Model [model]{.variable}`) {`\
[[Product [product]{.variable} = [new]{.keyword} Product();]{.indent}\
[[product]{.variable}.setName([productForm]{.variable}.getName());]{.indent}\
[[product]{.variable}.setPrice([productForm]{.variable}.getPrice());]{.indent}\
[[product]{.variable} = [prodRepo]{.field}.save([product]{.variable});]{.indent}]{.focus}\
[[model]{.variable}.addAttribute(["product"]{.string}, [product]{.variable});]{.indent}\
[[return]{.keyword} ["product/result"]{.string};]{.indent}\
`}`
:::

## 更新処理 {#p114-f51}

- 登録と同じく[saveメソッド]{.red}を利用すると、更新処理が実行できる
    - [エンティティの主キーの値の有無によって処理が自動的に区別される]{.red}
    - 入力値の主キーの有無で分岐を作り、同じメソッド内で両方の処理ができる

::: snippet
[@PostMapping]{.annotation}(["/update"]{.string})\
[public]{.keyword} String updateProduct(ProductForm [productForm]{.variable}, \
[Model [model]{.variable}]{.indent}`) {`\
[Product [product]{.variable} = [new]{.keyword} Product();]{.indent}\
[[[product]{.variable}.setId([productForm]{.variable}.getId());]{.focus}]{.indent}\
[[product]{.variable}.setName([productForm]{.variable}.getName());]{.indent}\
[[product]{.variable}.setPrice([productForm]{.variable}.getPrice());]{.indent}\
[[product]{.variable} = [prodRepo]{.field}.save([product]{.variable});]{.indent}\
[[model]{.variable}.addAttribute(["product"]{.string}, [product]{.variable});]{.indent}\
[[return]{.keyword} ["product/result"]{.string};]{.indent}\
`}`
:::

::: callout
[Productエンティティに]{.bold}[id]{.red .bold}[をセットしてないとInsert]{.bold}\
[セットしているとUpdate]{.red .bold}
:::

## 削除処理 {#p122-f59}

- [deleteById(主キー) メソッド]{.red}を実行すると、削除できる
- JpaRepositoryの親インタフェースに既に定義済み
- 戻り値はないので、実行するだけ
- 「[redirect:/ ControllerのメソッドのURL]{.red}」でHTMLではなく、メソッドからメソッドへ遷移も可能

::: snippet
[@GetMapping]{.annotation}([`"/delete/{id}"`]{.string})\
[public]{.keyword} String deleteProduct([@PathVariable]{.annotation} [int]{.keyword} [id]{.variable}`) {`\
[[[prodRepo]{.field}.deleteById([id]{.variable});]{.focus}]{.indent}\
[[return]{.keyword .u} ["redirect:/product/findAll"]{.string};]{.indent}\
`}`
:::

## 【参考】 Serviceクラスでビジネスロジックを分離 {#p125-f64}

- 本来、[Controllerは値の受け渡しと画面遷移のみ担当]{.red}する
- DB処理等の[ビジネスロジックはService側に定義]{.red}した方が望ましい
- Serviceインタフェースと、サービス実装クラスの2つの部品が必要
- メソッドの具体的な処理が裏で生成されないので、自作が必要

::: architecture
### 今までの構造

[Web フォーム\
UI]{.web}

Controller

[Entity]{.entity} [Repository]{.repo}

[DB]{.database}
:::

::: {.architecture .service}
### 保守性が高くなる[実践的な構造]{.line}

[Web フォーム\
UI]{.web}

Controller

[Service]{.business}

[Entity]{.entity} [Repository]{.repo}

[DB]{.database}
:::

## 章のまとめ {#p132-f69}

1. Spring Data JPAの利用
2. エンティティの定義
3. リポジトリの定義
4. 全件検索
5. 条件検索
6. 登録処理
7. 更新処理
8. 削除処理
9. 【参考】Serviceクラスでビジネスロジックを分離

## 章の概要 {#p135-f01}

1. 基本的なログイン機能の実装
2. セッションによるユーザ情報の保持
3. ログイン時の入力チェック

## 基本的なログイン機能の実装 {#p136-f02}

- ログイン機能は、DB内のユーザテーブルを検索する必要がある

::: data-grid
| No | 論理名称 | 物理名称 | データ型 | 制約 | 備考 |
|---|---|---|---|---|---|
| 1 | 社員番号 | `emp_id` | INT | PRIMARY　KEY | - |
| 2 | パスワード | password | VARCHAR(15) | NOT　NULL | - |
| 3 | 社員名 | `emp_name` | VARCHAR(30) | NOT　NULL | - |
:::

::: {.snippet .login-view}
[@GetMapping]{.annotation}(["/"]{.string .login-path})\
[public]{.keyword} `String showLoginView() {`\
[[return]{.keyword .u} [`"login_input"`]{.string};]{.indent}\
`}`
:::

::: callout
[empIdとpasswordの]{.bold}[AND検索]{.red .bold}[を行う。]{.bold}\
[1文字でも誤りがあると、nullを取得するので、認証として利用することができる]{.bold}
:::

::: {.snippet .login}
[@PostMapping]{.annotation}(["/login"]{.string})\
[public]{.keyword} String login(UserForm [userForm]{.variable}`) {`\
[User [user]{.variable} = [[userRepo]{.field}.findByEmpIdAndPassword([userForm]{.variable}.getEmpId(),\
[userForm]{.variable}.getPassword());]{.focus .lookup}]{.indent}\
[System.[out]{.field}.println([user]{.variable});]{.indent}\
[[if]{.keyword} ([user]{.variable} == [null]{.keyword}`) {`]{.indent}\
[[[return]{.keyword .u} ["redirect:/"]{.string};]{.focus .redirect} [//検索結果がnullなら、再度ログイン画面へ]{.comment}]{.nested}\
[`}`]{.indent}\
[[return]{.keyword .u} [`“main_page”`]{.string}; [//検索結果がnull以外なら、メイン画面へ]{.comment}]{.indent}\
`}`
:::

## セッションによるユーザ情報の保持 {#p142-f07}

- ログインユーザの情報をModelに格納すると、システム全域で利用できない
- [Sessionに格納すると、全ての画面から参照できる]{.red .bold}

::: snippet
[@PostMapping]{.annotation}(["/login2"]{.string})\
[public]{.keyword} String loginSession(UserForm [userForm]{.variable}, [HttpSession [session]{.variable}]{.focus}`) {`\
[User [user]{.variable} = [userRepo]{.field}.findByEmpIdAndPassword(]{.indent}\
[[userForm]{.variable}.getEmpId(), [userForm]{.variable}.getPassword());]{.nested}\
[[if]{.keyword} ([user]{.variable} == [null]{.keyword}) `{` [return]{.keyword} ["redirect:/2"]{.string}; `}`]{.indent}\
[[[session]{.variable}.setAttribute(["userData"]{.string}, [user]{.variable});]{.focus}]{.indent}\
[[return]{.keyword} ["main_page_session"]{.string};]{.indent}\
`}`
:::

::: {.snippet .session}
[`<p`]{.tag} [th:text]{.red}[=]{.tag}[`"${session.userData.empName}"`]{.blue}[`></p>`]{.tag}
:::

::: main-page
![ログインユーザ名を右上に表示](slide-assets/p142-f07-image6.png)
:::

::: callout
[全画面の右上に、このコードを挿入すると、画面を切り替えても]{.red}\
[ログインユーザ名をずっと表示できる]{.red}
:::

[`※@SessionAttributes("userData")`]{.red .bold .u}[で、Modelの属性をセッションに保持する方法もある]{.bold .u}

## ログイン時の入力チェック {#p148-f12}

::: login-errors
![ログイン画面の入力エラー](slide-assets/p148-f12-image6.png)
:::

- ValidationアノテーションをFormのフィールドに付与することで、\
  入力チェックを簡略化できる

::: snippet
[public]{.keyword} [class]{.keyword} `UserForm {`\
[[[@NotNull]{.annotation}(message = ["社員番号を入力してください"]{.string})]{.focus}]{.indent}\
[[private]{.keyword} Integer [empId]{.field};]{.indent}\
[[[@NotBlank]{.annotation}(message = ["パスワードを入力してください"]{.string})]{.indent}\
[[@Size]{.annotation}(max = 15, message = ["15文字以内で入力してください"]{.string})]{.indent}]{.focus .validation}\
[[private]{.keyword} String [password]{.field};]{.indent}\
[[@Size]{.annotation}(max = 30)]{.indent}\
[[private]{.keyword} String [empName]{.field};]{.indent}\
`}`
:::

## 【参考】その他のValidationアノテーション {#p157-f18}

| アノテーション | 使用するタイミング | 使用できる型 | 使用例 |
|---|---|---|---|
| @NotNull | フィールドが null でないことを保証する時に使用。 | String以外の型 | @NotNull int price; |
| @NotEmpty | 文字列、コレクション、マップ、配列が空でないことを保証。 | 文字列、コレクション、マップ、配列 | `@NotEmpty List<String> items;` |
| @NotBlank | 文字列が null、空、空白でないことを保証。 | 文字列 | @NotBlank String description; |
| @Size | 文字列、コレクション、マップ、配列のサイズ/長さの制限設定。 | 文字列、コレクション、マップ、配列 | @Size(min = 2, max = 30) String username; |
| @Min | 数値が特定の最小値 以上であることを保証。 | 数値型 | @Min(1000, message=“1000以上の値を入力してください”) int age; |
| @Max | 数値が特定の最大値 以下であることを保証。 | 数値型 | @Max(10000) int price; |
| @Email | 文字列が電子メールアドレス の 形式であることを保証。 | 文字列 | @Email String email; |
| @Pattern | 文字列が指定された正規表現と一致することを保証。 | 文字列 | `@Pattern(regexp = "[0-9]+") String zipcode;` |
| @Positive | 数値が正（0より大きい）であることを保証。 | 数値型 | @Positive int quantity; |
| @PositiveOrZero | 数値が0以上であることを保証。 | 数値型 | @PositiveOrZero int stock; |

## 【参考】メッセージのカスタマイズ {#p159-f19}

- [型の不一致や、日付の入力エラー]{.red}は、[自動チェック]{.red}が入る
    - しかし、メッセージのカスタマイズが必要

::: type-error
![数値型の不一致によるエラー](slide-assets/p159-f19-image6.png)
:::

- [messages.properties]{.red .bold}ファイルを記述し、\
  メッセージをカスタマイズできる

::: snippet
typeMismatch.java.lang.Integer=[整数を入力してください]{.string}\
typeMismatch.java.lang.Double=[小数点を入力してください]{.string}\
typeMismatch.java.util.Date=[正しい日付を入力してください]{.string}
:::

## 章のまとめ {#p162-f25}

1. 基本的なログイン機能の実装
2. セッションによるユーザ情報の保持
3. ログイン時の入力チェック

## 章の概要 {#p166-f01}

1. Thymeleafの基本構文
2. CSSとJavaScriptの適用
3. レイアウト機能

## Thymeleafの基本構文 {#p167-f02}

- HTMLタグに「th:text」や「th:value」といった独自の属性を追加し、テンプレートに組み込むことができる。
- 以下のコードで、thymeleaf独自の属性・式を利用可能

::: snippet
[`<html`]{.tag} [xmlns:th]{.red}[=]{.tag}["http://www.thymeleaf.org"]{.blue}[`>`]{.tag}
:::

- th:text
    - [`例）<td`]{.tag .bold} [th:text]{.red .bold}[=]{.tag .bold}[“${product.id}”]{.blue .bold}[`></td>`]{.tag .bold}
    - 自動エスケープ機能が内蔵され、\
      [`<script>悪質なコード</script>`]{.red}\
      上記のようなデータを無効化できる

## 動的にイメージとリンク生成(th:attr) {#p170-f03}

- [属性を変更できる。 th:attr=“属性名=属性値”]{.red .bold}
    - th:each文内で、[aタグのhref属性やimgタグのsrc属性]{.red}を動的に変えられる
    - 複数の属性は、コンマ(,)区切りで記述可能
- リンクとイメージの動的挿入

::: snippet
[`<tr`]{.tag} [th:each]{.red}[=]{.tag}[`"product: ${products}"`]{.blue}[`>`]{.tag}\
[[`<td><a`]{.tag} [th:attr]{.red}[=]{.tag}["[href]{.highlight}`=@{/product/findById/} + ${product.id}"`]{.blue}\
[th:text]{.red}[=]{.tag}[`"${product.name}"`]{.blue}[`></a></td>`]{.tag}]{.focus}\
[`<td><img`]{.tag}\
[[th:attr]{.red}[=]{.tag}["[src]{.highlight}`=@{/images/product} + ${product.id} + @{.png},`]{.blue}\
[`alt=${product.name}, width=60, height=60"`]{.blue} [`/></td>`]{.tag}]{.focus}\
[`</tr>`]{.tag}
:::

::: result-arrow
![ブラウザが受け取るHTML](slide-assets/p170-f03-image6.png)
:::

## 条件式による表示制御(th:if) {#p175-f09}

- [th:ifと、th:unless]{.red}で条件による表示制御ができる

::: snippet
[`<!-- 価格が30000より大きい場合、赤色で価格を表示 -->`]{.note}\
[`<td`]{.tag} [[th:if]{.red}[=]{.tag}[`"${product.price > 30000}"`]{.blue}]{.highlight} [th:text]{.red}[=]{.tag}[`"${product.price}"`]{.blue}\
[[style]{.red}[=]{.tag}["color: red;"]{.blue}]{.focus}[`></td>`]{.tag}

[`<!-- 価格が30000以下の場合、通常のスタイルで価格を表示 -->`]{.note}\
[`<td`]{.tag} [[th:unless]{.red}[=]{.tag}[`"${product.price > 30000}"`]{.blue}]{.highlight}\
[th:text]{.red}[=]{.tag}[`"${product.price}"`]{.blue}[`></td>`]{.tag}
:::

::: prices
![3万円を超える価格だけ赤く表示](slide-assets/p175-f09-image6.png)
:::

::: {.callout .normal}
[unlessは条件式の逆の条件のHTMLを表示する]{.red .bold}
:::

::: {.callout .special}
[th:ifの条件式により]{.red .bold}\
[赤文字で表示される]{.red .bold}
:::

## CSSとJavaScriptの適用 {#p178-f10}

![staticフォルダの構成](slide-assets/p178-f10-image6.png)

::: folder
- src/main/resources/[static]{.red}フォルダに格納
:::

- `CSSファイルは、<head>内に読み込みコードを挿入`

::: snippet
[`<head>`]{.tag}\
[`<link`]{.tag} [rel]{.red}[=]{.tag}["stylesheet"]{.blue} [th:href]{.red}[=]{.tag}[`"@{/css/style.css}"`]{.blue} [`/>`]{.tag}
:::

- `JavaScriptファイルは、</body>の直前に読み込みコードを挿入`

::: snippet
[`<script`]{.tag} [th:src]{.red}[=]{.tag}[`"@{/js/script.js}"`]{.blue}[`></script>`]{.tag}\
[`</body>`]{.tag}
:::

## レイアウト機能 {#p181-f13}

- 共通のデザイン(レイアウト)ファイル
    - `以下の属性をレイアウト用の<html>に追記`

::: snippet
[xmlns:layout]{.red}[=]{.tag}["http://www.ultraq.net.nz/thymeleaf/layout"]{.blue}
:::

::: steps
- 共通デザイン定義後、[コンテンツが配置される場所を用意]{.red}
:::

::: snippet
[`<main`]{.tag} [layout:fragment]{.red}[=]{.tag}[`"main_content"`]{.blue}[`>`]{.tag}\
[`<!-- 各ページ固有のコンテンツがここに入ります -->`]{.note}\
[`</main>`]{.tag}
:::

- コンテンツ用のHTMLファイル
    - `以下の属性をコンテンツ用の<html>に追記`

::: snippet
[xmlns:layout]{.red}[=]{.tag}["http://www.ultraq.net.nz/thymeleaf/layout"]{.blue}\
[layout:decorate]{.red}[=]{.tag}[`“~{`]{.blue} [layout.htmlのURL]{.red .u} [`}"`]{.blue}[`>`]{.tag}
:::

::: steps
- コンテンツをlayout:fragmentのコードで囲むだけ
:::

::: snippet
[`<main`]{.tag} [layout:fragment]{.red}[=]{.tag}[`“main_content”`]{.blue}[`>`]{.tag} [`~コンテンツ~`]{.lime} [`</main>`]{.tag}
:::

## 章のまとめ {#p190-f19}

1. Thymeleafの基本構文
2. CSSとJavaScriptの適用
3. レイアウト機能

## 章の概要 {#p194-f01}

1. 外部参照を持つエンティティの定義
2. 外部参照を用いた検索
3. 外部参照付きのデータ登録
4. 複雑なSQL文の操作方法

## 外部参照を持つエンティティの定義 {#p195-f02}

- 外部参照関係をエンティティで再現することで、複数のテーブルのデータを結合して検索できる。

::: relations
- [リレーションの種類]{.bold}
    - [1対多（One-to-Many）]{.bold}:\
      1つのカテゴリに複数の商品が紐付く。
    - [多対1（Many-to-One）]{.bold}:\
      複数の商品が1つのカテゴリに属する。
:::

:::: relation
### [参照先(Category)]{.bold}

::: snippet
[@OneToMany]{.annotation}(mappedBy = ["category"]{.string})\
[private]{.keyword} `List<Product>` [productList]{.field};
:::

::: callout
[mappedBy:]{.bold}\
[対応するProductエンティティのフィールド名]{.bold}
:::
::::

:::: relation
### [参照元(Product)]{.bold}

::: snippet
[@ManyToOne]{.annotation}\
[@JoinColumn]{.annotation}(name = [`"category_id"`]{.string})\
[private]{.keyword} Category [category]{.field};
:::

::: callout
[@JoinColumn:]{.bold}\
[外部キーの列名を指定]{.bold}
:::
::::

## 外部参照を用いた検索 {#p203-f04}

- エンティティ間の外部参照の定義後は、結合後のリストを取得できる

::: snippet
`List<Product>` [list]{.variable} = [prodRepo]{.field}.findAll();
:::

:::: joined
::: data-grid
| id [(商品番号)]{.line} | name [(商品名)]{.line} | price [(商品価格)]{.line} |
|---|---|---|
| 2 | ゲーミングモニター | 20000 |
| 3 | ノートパソコン | 50000 |
| 4 | 2ドア冷蔵庫 | 50000 |
| 5 | コンパクト冷蔵庫 | 15000 |
:::

::: category
### categoryフィールド

| id [(カテゴリ番号)]{.line} | name [(カテゴリ名)]{.line} |
|---|---|
| 1 | テレビ・モニター |
| 2 | コンピュータ |
| 3 | 冷蔵庫 |
| 3 | 冷蔵庫 |
:::
::::

- 出力時は、以下のように出力する

::: snippet
`<`[td]{.link} th:text="[`${product.category.name}`]{.teal}`"></`[td]{.link}`>`
:::

## 【参考】 検索結果のエラーハンドリング {#p208-f06}

- th:if / th:unlessを活用する
- Thymeleaf上で出力時に[null有無による分岐]{.bold}を作る必要がある

::: snippet
[@GetMapping]{.annotation}(["/findById"]{.string})\
[public]{.keyword} String showProductById([int]{.keyword} [id]{.variable}, Model [model]{.variable}`) {`\
[Product [product]{.variable} = [prodRepo]{.field}.findById([id]{.variable}).[orElse(null);]{.red}]{.indent}\
[[model]{.variable}.addAttribute(["product"]{.string}, [product]{.variable});]{.indent}\
[[return]{.keyword .u} ["product/detail"]{.string};]{.indent}\
`}`
:::

::: snippet
[`<!-- 商品が見つからない場合 -->`]{.note}\
`<`[div]{.blue} [th]{.blue}:if=[`"${product == null}"`]{.property}`>`\
[`<`[p]{.blue}`>商品情報がありません。</`[p]{.blue}`>`]{.indent}\
[`<`[a]{.blue} [href]{.blue}=["/product/"]{.property}`>メニューに戻る</`[a]{.blue}`>`]{.indent}\
`</`[div]{.blue}`>`
:::

## 外部参照付きのデータ登録 {#p213-f10}

- 一般的に、外部参照状態のフィールド登録時は選択式にし、\
  データベースからのリストと同期させる

::: snippet
`カテゴリ：<`[select]{.blue} [name]{.blue}=["categoryId"]{.property} `required>`\
`<`[option]{.blue} [value]{.blue}=[""]{.property}`>選択してください</`[option]{.blue}`>`\
`<`[option]{.blue} [th]{.blue}:each= [`" category : ${categories} "`]{.property} [th]{.blue}:[text]{.blue}= [`" ${category.name}"`]{.property}\
[th]{.blue}:[value]{.blue}=[`"${category.id}"`]{.property} `> </`[option]{.blue}`>`\
`</`[select]{.blue}`>`
:::

- 登録・更新時は、Formで取得したデータをエンティティへコピーするため、外部参照状態のフィールドを明示的に追記する

::: snippet
[@ManyToOne]{.annotation}\
[@JoinColumn]{.annotation}(name = [`"category_id"`]{.string}, [insertable = false, updatable = false]{.red})\
[private]{.keyword} Category [category]{.field}; [// カテゴリオブジェクト]{.comment}\
[`@Column(name = "category_id")`]{.red}\
[private Integer categoryId;]{.red} [// カテゴリID]{.comment}
:::

::: snippet
[product.setCategoryId(productForm.getCategoryId());]{.red}
:::

## 複雑なSQL文の操作方法 {#p222-f15}

- 複雑な検索仕様は、JPAのメソッド命名ルールだけでは\
  メソッド名が非常に長くなるので、厳しい場合がある

![複数列で検索するリポジトリメソッドの宣言](slide-assets/p222-f15-image6.png)

![検索メソッドの呼び出し](slide-assets/p222-f15-image8.png)

- SQLと似ている[JPQL]{.red .bold}を使用すると、簡略なメソッド名で\
  複雑な検索仕様も対応できる

::: jpql
![JPQLによるキーワード検索](slide-assets/p222-f15-image7.png)
:::

## JPQLの基本構文 {#p225-f16}

- テーブル名や列名の代わりに[エンティティ名やフィールド名]{.bold}を利用する
- リポジトリに定義する抽象メソッドの上に\
  [@Query]{.bold}アノテーションを付与することで記述できる
- WHERE文で動的パラメータを記述する場合は、\
  パラメータ名とメソッドの引数名を[必ず一致]{.red .bold}させる

::: snippet
[@Query]{.annotation}(["SELECT p FROM Product p WHERE p.id = [:id]{.query-id}"]{.string})\
Product findProductById([int]{.keyword} [id]{.variable .parameter-id});
:::

- エンティティ間の外部参照状態なら、\
  JOIN文を明示的に記述しなくても、結合後のデータを取得できる
- LIKE文の場合は、JPQL内にワイルドカードを記述する

::: snippet
[@Query]{.annotation}(["SELECT p FROM Product p WHERE p.name LIKE %:name% AND p.price = :price"]{.string})\
`List<Product> findByNameContainingAndPrice(String` [name]{.variable}, [int]{.keyword} [price]{.variable});
:::

## 章のまとめ {#p236-f19}

1. 外部参照を持つエンティティの定義
2. 外部参照を用いた検索
3. 外部参照付きのデータ登録
4. 複雑なSQL文の操作方法

## 章の概要 {#p240-f01}

1. Bootstrapとは
2. Bootstrapの導入方法
3. Bootstrapを使ったスタイルの適用
4. テーブル
5. グリッドシステムを使ったレスポンシブデザイン
6. フォーム

## Bootstrapとは {#p241-f02}

![Bootstrap](slide-assets/p241-f02-image6.png)

- フロントエンド開発のためのCSSフレームワーク
- Bootstrapが用意しているデザインを利用すれば\
  良いので、[一貫性があって、開発効率がいい]{.red}
- 画面サイズに応じて、要素のサイズも変わるので、\
  [どんな端末でも問題なく表示できる]{.red}
- [クラス名が機能を表している]{.red}ので、直感的

## Bootstrapの導入方法 {#p245-f05}

- CDN又はローカルから専用のCSS・JSファイルを読み込む
- CDNの方が簡単に導入できるが、インターネット環境必須
- ローカルの方は、仕様のカスタマイズが可能

::: snippet
`<`[head]{.blue}`>`\
[`<!--CDNからBootstrap CSS導入-->`]{.note}\
`<`[link]{.blue} [href]{.blue}=["https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css"]{.property}\
[rel]{.blue}=["stylesheet"]{.property}`>`

[`<!--ローカルからBootstrap CSS導入 -->`]{.note}\
`<`[link]{.blue} [rel]{.blue}=["stylesheet"]{.property} [th]{.blue}:[href]{.blue}=[`"@{/css/bootstrap.min.css}"`]{.property} `/>`\
`</`[head]{.blue}`>`
:::

::: snippet
[`<!-- CDNからBootstrapのJSを導入-->`]{.note}\
`<`[script]{.blue} [src]{.blue}=["https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/js/bootstrap.bundle.min.js"]{.property}`>`\
`</`[script]{.blue}`>`

[`<!-- ローカルからBootstrapのJSを導入-->`]{.note}\
`<`[script]{.blue} [th]{.blue}:[src]{.blue}=[`"@{/js/bootstrap.bundle.min.js}"`]{.property}`></`[script]{.blue}`>`\
`</`[body]{.blue}`>`
:::

## Bootstrapを使ったスタイルの適用 {#p250-f08}

- 殆どのレイアウト・デザインは、Bootstrapに用意されている
- [公式サイトや、まとめサイトなどを参照]{.red}しながら、適切に適用する
- テキスト・背景・ボタンの色名は、以下の単語を使う

![Bootstrapのボタンと配色](slide-assets/p250-f08-image6.png)

## テーブル {#p262-f20}

- `<table> <thead> <tbody>にクラスを付与することで、簡単にテーブルのスタイルをカスタマイズ可能`

![横スクロールに対応した表](slide-assets/p262-f20-image6.png)

::: snippet
[`<div`]{.tag} [class]{.alert}[=]{.attr}["table-responsive"]{.blue}[`>`]{.tag}\
[[`<table`]{.tag} [class]{.alert}[=]{.attr}["table table-striped table-bordered]{.blue}]{.indent}\
[[table-hover table-sm text-nowrap"]{.blue}[`>`]{.tag}]{.nested}\
[[`<thead`]{.tag} [class]{.alert}[=]{.attr}["text-center table-dark"]{.blue}[`>`]{.tag}]{.indent}\
[[～データ～]{.attr}]{.nested}
:::

## グリッドシステムを使ったレスポンシブデザイン {#p265-f22}

- 画面サイズに応じて、レイアウトが自動調整
- `コンテナ>行>列の構造で、`[列は12分割]{.red}
- [col-〇で、どのように列を分割するか決める]{.red}
- `</div>の横に、コメントを付けると分かりやすい`

![12列を6列、3列、3列に分割](slide-assets/p265-f22-image6.png)

::: snippet
[`<div`]{.tag} [class]{.alert}[=]{.attr}["container"]{.blue}[`>`]{.tag}\
[[`<div`]{.tag} [class]{.alert}[=]{.attr}["row"]{.blue}[`>`]{.tag}]{.indent}\
[[`<div`]{.tag} [class]{.alert}[=]{.attr}["col-6"]{.blue}[`>`]{.tag}[Column 1]{.attr}[`</div>`]{.tag}]{.nested}\
[[`<div`]{.tag} [class]{.alert}[=]{.attr}["col-3"]{.blue}[`>`]{.tag}[Column 2]{.attr}[`</div>`]{.tag}]{.nested}\
[[`<div`]{.tag} [class]{.alert}[=]{.attr}["col-3"]{.blue}[`>`]{.tag}[Column 3]{.attr}[`</div>`]{.tag}]{.nested}\
[[`</div>`]{.tag} [`<!-- END row1-->`]{.note}]{.indent}\
[`</div>`]{.tag}[`<!-- END container-->`]{.note}
:::

## フォーム {#p272-f27}

- 検索フォームと、登録フォームの実装方法が異なる
- 検索フォームの場合、グリッドシステムを利用して[フォームとボタンを横並び]{.red}にできる
- [label要素]{.red}は、入力フォームの説明を表示するための要素で、フォームと並べることが推奨される

| 種類 | 付与するclass名 |
|---|---|
| ラベル | form-label [form-check-label]{.line} [(radio/checkboxの項目ラベルに付与)]{.line} |
| テキスト・パスワード | form-control |
| ラジオボタン・チェックボックス | form-check (グループに付与) [form-check-inline (横並び用)]{.line} [form-check-input]{.line} |
| セレクトメニュー | form-select |

## 章のまとめ {#p280-f34}

1. Bootstrapとは
2. Bootstrapの導入方法
3. Bootstrapを使ったスタイルの適用
4. テーブル
5. グリッドシステムを使ったレスポンシブデザイン
6. フォーム

## 【参考】 Spring Initializrで新規プロジェクト作成 {#p286-f08}

- 「Spring Initializr」を利用すれば、元々複雑な構成の\
  [Springプロジェクトを簡単に作成できる]{.red}
- プロジェクト作成時から、必要な外部ライブラリを導入可能
- Spring Bootのバージョンは、選択できる期限があるため、\
  バージョンアップする度に、[旧バージョンは選択できなくなることもある]{.red}
