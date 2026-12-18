## コースの目標 {#p009-f01}

- Spring Bootの基本概念を説明できる
- MVCパターンに基づいてWebアプリケーションを作成できる
- Spring Data JPAを使ってデータベースを操作できる
- Validationライブラリを使って入力チェックを実装できる
- Thymeleafのタグを使って動的なページテンプレートを作成できる

## コースの概要 {#p010-f02}

::: plain
- 第1章 Spring Bootと開発環境の概要
- 第2章 Spring Webアプリケーション
- 第3章 Spring Data JPA
- 第4章 セッションと入力チェック
- 第5章 ThymeleafとWebページデザイン
- 第6章 【参考】外部参照と複雑なSQL操作
- 第7章 【参考】Bootstrap
- 付録 A 環境構築手順
- 付録 B よく起きるエラーまとめ
:::

## コースの位置付け {#p011-f03}

::: diagram
Javaによるデータ構造とアルゴリズム

Javaによるオブジェクト指向プログラミング

Javaシステムプログラミング ～ストリーム、コレクションなど～

Javaデータベースプログラミング

サーブレット&JSPプログラミング

**Spring Boot 入門 ～サーブレット&JSPからのステップアップ～**
:::

## テキストの構成 {#structure}

- 章扉(章の目標)
- 章の概要
- 本文
- 章のまとめ

## 章の概要 {#p017-f01}

## フレームワークとは {#p018-f02}

- フレームワークは、アプリケーションに共通する処理をまとめて提供する
- 開発者はルールに沿って、業務に必要な処理を実装する

:::: columns
::: column
![サーブレットとJSP](slide-assets/p018-f02-image6.png){height=145}

### サーブレットとJSPを使う場合

- リクエストの受け取りや画面遷移を自分で実装する
- JDBC APIでデータベースを操作する
:::

::: column
![Spring Framework](slide-assets/p018-f02-image7.png){height=145}

### フレームワークを使う場合

- 画面遷移やデータの一時保持に共通の仕組みを利用する
- データベースへのアクセスに必要なコードを減らせる
:::
::::

## Spring Framework {#p019-f03}

- JavaでWebアプリケーションを開発するためのフレームワーク

:::: columns
::: {.column .wide}
### DI（依存性注入）

必要な部品を外から受け取る。倉庫からリモコンを渡してもらうように、使う側は部品を作らずに利用できる。

### MVCのサポート

データ処理、画面表示、リクエストの制御を分け、変更箇所を絞りやすくする。

### ライブラリの統合

データベースへのアクセスや画面テンプレートに使うライブラリを組み合わせられる。
:::

::: column
![Spring](slide-assets/p019-f03-image6.png){width=390}
:::
::::

## Spring Bootとは {#p021-f04}

- Spring Frameworkを使うための初期設定を自動化する
- 本コースではSpring Bootを使って開発環境を整える

:::: columns
::: column
### 手作業で環境を構築する場合

- 必要なライブラリとバージョンの組み合わせを調べる
- アプリケーションで使うBeanを個別に設定する
:::

::: column
### Spring Bootを使う場合

- スターターで関連するライブラリをまとめて導入する
- 依存関係に応じて多くのBeanを自動で設定できる

![Spring Boot](slide-assets/p021-f04-image6.png){width=250}
:::
::::

## Mavenでライブラリ管理 {#p024-f07}

:::: columns
::: column
### 手動で管理する場合

- 必要なJARファイルを探してダウンロードする
- ファイルをコピーし、プロジェクトに登録する
- ライブラリ間の依存関係やバージョンを自分で管理する
:::

::: column
### Mavenで管理する場合

- `pom.xml` に依存関係を記述する
- Mavenが依存関係を解決し、必要なファイルを取得する
- 設定ファイルを共有して、ほかの開発者も同じ構成でビルドできる
:::
::::

ビルドツールには、MavenのほかにGradleもある。

## 章のまとめ {#p029-f15}

## 章の概要 {#p033-f01}

## Webアプリケーションの概要 {#p034-f02}

- ブラウザーとWebアプリケーションサーバーは、HTTPで通信する
- 例として、ブラウザーで `http://www.example.com/index.html` を開く

### リクエスト　ブラウザーからサーバーへ

::: flow
- [ブラウザー]{.client} URLを入力する
- [HTTPリクエスト]{.message} `GET /index.html`
- [サーバー]{.server} Springが要求を受け取る
:::

### レスポンス　サーバーからブラウザーへ

::: flow
- [サーバー]{.server} ページを生成する
- [HTTPレスポンス]{.message} HTMLを返す
- [ブラウザー]{.client} ページを表示する
:::

リンクをクリックして別のページに移ると、次のリクエストが送られる。

## 【参考】サーブレットについて {#p036-f03}

### サーブレットの役割

- JavaのWebアプリケーションでリクエストを受け取り、レスポンスを返す
- 例えば、`HttpServlet` を継承してリクエストに対応するメソッドを実装する

### サーブレットで個別に実装する場合の課題

- パラメータの取り出しや画面遷移のために、同じような処理を何度も書く

### Spring MVCを使う場合

- 共通のサーブレットがリクエストを受け付ける
- 開発者はControllerに、URLごとに実行する処理を定義する

## MVCパターンとSpringアプリケーションの流れ {#p038-f05}

- Modelは業務処理、Viewは表示、Controllerは入力と画面遷移を担う
- 2.5節の `LoginController3` を例に、リクエストと表示の流れを追う

### 入力画面を開く

::: flow
- [① ブラウザー]{.client} `GET /login3`
- [② Controller]{.server} `showLoginView`
- [③ View]{.view} `login_input3.html`
:::

### 入力した値を送信し、結果を表示する

::: flow
- [④ ブラウザー]{.client} `POST /login3`
- [⑤ Controller]{.server} `doLogin` で `UserForm` を受け取る
- [⑥・⑦ Model]{.model} `user` という名前でフォームを格納する
- [⑧・⑨ View]{.view} `login_success.html` で値を表示する
:::

## Controllerの基本 {#p039-f06}

- Controllerはリクエストを受け取り、処理結果に応じてビューを選ぶ

:::: columns
::: column
### URLとメソッドの対応

- クラスに `@Controller` を付ける
- `@GetMapping` でGETリクエストのURLとメソッドを結び付ける
- 戻り値でビュー名を指定する
:::

::: column
```java
@Controller
public class IndexController {
    @GetMapping("/index")
    public String index() {
        return "index";
    }
}
```
:::
::::

### ビューの作成

Thymeleafが `index.html` を使ってブラウザーに返す画面を生成する。

## データ送信とパラメータの取得 {#p047-f20}

- 同じURLでも、HTTPメソッドに応じて処理を分けられる
- 画面の表示にはGET、入力データを送る処理にはPOSTを使う

```java
@GetMapping("/login")
public String showLoginView() {
    return "login_input";
}

@PostMapping("/login")
public String doLogin(int id, String password) {
    // 受け取った値でログイン処理を行う
    return "index";
}
```

入力欄の `name` 属性と引数名を一致させると、Springが値を引数に渡す。

## Formクラスでパラメータ取得 {#p053-f25}

- 複数の入力値を一つのオブジェクトで受け取る
- 入力欄の `name` 属性とFormクラスのフィールド名を一致させる

:::: columns
::: column
### フォームの値を保持するクラス

```java
public class UserForm {
    private int id;
    private String password;

    // GetterとSetterを定義
}
```
:::

::: column
### Controllerで受け取る処理

```java
@PostMapping("/login2")
public String doLogin(
        UserForm userForm) {
    int id = userForm.getId();
    // 入力値を使う処理
    return "index";
}
```
:::
::::

Springが `UserForm` の各フィールドにリクエストパラメータを設定する。

## ControllerからViewへのデータ処理 {#p057-f31}

### ControllerでModelに格納する

- メソッドの引数で `Model` を受け取り、名前を付けて値を格納する

```java
@PostMapping("/login3")
public String doLogin(UserForm userForm, Model model) {
    model.addAttribute("user", userForm);
    return "login_success";
}
```

### Thymeleafで値を表示する

- 式の `user` は格納時の名前、`id` は参照するプロパティを表す

```html
社員番号　：<span th:text="${user.id}"></span><br>
パスワード：<span th:text="${user.password}"></span>
```

## 章のまとめ {#p062-f33}

## 章の概要 {#p065-f01}

## Spring Data JPAの利用 {#p066-f02}

- データベースのテーブルとJavaのクラスを対応付ける
- 基本的な検索や登録では、SQLを直接書かずにデータを操作できる
- Spring Data JPAとデータベースのドライバーをプロジェクトに追加する

### application.propertiesの設定例

```properties
# MySQLの接続先
spring.datasource.url=jdbc:mysql://localhost/spring_sample
spring.datasource.username=ユーザー名
spring.datasource.password=パスワード
```

接続先のデータベース名と認証情報は、実習環境に合わせて指定する。

## エンティティの定義 {#p072-f09}

- エンティティは、テーブルの1行をJavaのオブジェクトとして表す

:::: columns
::: column
### productテーブル

| 列 | 型 | 制約 |
|---|---|---|
| `id` | INT | 主キー、自動採番 |
| `name` | VARCHAR(30) | NOT NULL |
| `price` | INT | NOT NULL |

`@Id` は主キー、`@GeneratedValue` は値の生成方法を指定する。
:::

::: {.column .wide .dense}
### Productクラス

```java
@Data
@Entity
@Table(name = "product")
public class Product {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer id;
    @Column(length = 30, nullable = false)
    private String name;
    @Column(nullable = false)
    private Integer price;
}
```
:::
::::

## リポジトリの定義 {#p077-f13}

- リポジトリはデータベース操作を呼び出す窓口になる
- `JpaRepository` を継承すると、Springが実装を用意する

```java
import org.springframework.data.jpa.repository.JpaRepository;
import jp.co.trainocate.answer.entity.Product;

public interface ProductRepository
        extends JpaRepository<Product, Integer> {
}
```

| 型引数 | 例 | 対応するもの |
|---|---|---|
| 第1引数 | `Product` | 操作するエンティティ |
| 第2引数 | `Integer` | 主キーのフィールドの型 |

## 依存性の注入（DI） {#p079-f15}

- DIコンテナに登録した部品を、必要とするクラスに渡す
- リモコンを渡してもらうように、利用する側は部品の作り方を知らずに機能を呼び出せる

### フィールドに注入する例

```java
@Controller
public class ProductController {
    @Autowired
    private ProductRepository prodRepo;
}
```

Controllerでリポジトリを `new` する必要はない。利用する側と実装を分けると、部品を差し替えやすくなる。

## 【参考】DAOを使った全件検索 {#p082-f17}

- JDBCを使う場合は、DAOに接続、SQLの実行、検索結果の読み取りを実装する
- `ProductDAO` の `findByProductList` で商品を全件取得する例を考える

### サーブレットから呼び出す手順

1. DAOのインスタンスを生成する
2. 検索メソッドを呼び出し、結果をリストで受け取る
3. 取得したリストをリクエストスコープに格納する

```java
ProductDAO dao = new ProductDAO();
List<ProductBean> list = dao.findByProductList();
request.setAttribute("list", list);
```

## findAllメソッドで全件検索 {#p085-f18}

- `findAll()` は `JpaRepository` から継承するため、定義を追加する必要がない
- テーブルの各行に対応するエンティティをリストで受け取る

```java
List<Product> list = prodRepo.findAll();
```

### 商品を3件取得した場合の例

| id | name | price | リスト内のProduct |
|---|---|---|---|
| 1 | スマートテレビ | 30000 | `list.get(0)` |
| 2 | ゲーミングモニター | 20000 | `list.get(1)` |
| 3 | ノートパソコン | 50000 | `list.get(2)` |

先頭の商品名は `list.get(0).getName()` で参照できる。

## 主キーによる条件検索（findById） {#p090-f23}

- `findById(id)` は、主キーに一致する1件を `Optional<Product>` で返す
- この例では `orElse(null)` を使い、該当する商品がなければ `null` を受け取る

```java
@GetMapping("/findById")
public String showProductById(int id, Model model) {
    Product product = prodRepo.findById(id).orElse(null);
    model.addAttribute("product", product);
    return "product/detail";
}
```

| 指定したid | 取得する商品名 | 価格 |
|---|---|---|
| 1 | スマートテレビ | 30000 |
| 2 | ゲーミングモニター | 20000 |
| 3 | ノートパソコン | 50000 |

## 主キー以外の列による条件検索 {#p095-f30}

- リポジトリに `findBy` とフィールド名を組み合わせたメソッドを定義する
- `findByPrice` は指定した価格に一致する商品を検索する

```java
List<Product> findByPrice(Integer price);
```

```java
@GetMapping("/findByPrice")
public String showProductListByPrice(int price, Model model) {
    List<Product> list = prodRepo.findByPrice(price);
    model.addAttribute("products", list);
    return "product/list";
}
```

:::: {.columns .result}
::: column
![商品価格に20000を入力](slide-assets/p095-f30-image6.png){width=435}
:::
::: column
![価格20000のゲーミングモニターが見つかる](slide-assets/p095-f30-image7.png){width=410}
:::
::::

## 複数の列による条件検索 {#p099-f34}

- `And` でフィールド名を結ぶと、両方の条件に一致する商品を検索できる
- `Or` や `Not` を使った条件もメソッド名で表現できる

```java
List<Product> findByNameAndPrice(String name, Integer price);
```

```java
@GetMapping("/findByNameAndPrice")
public String showProductListByNameAndPrice(
        String name, int price, Model model) {
    List<Product> list = prodRepo.findByNameAndPrice(name, price);
    model.addAttribute("products", list);
    return "product/list";
}
```

:::: {.columns .result}
::: {.column .wide}
![商品名にノートパソコン、価格に50000を入力](slide-assets/p099-f34-image7.png){width=625}
:::
::: column
![両方の条件に一致した商品](slide-assets/p099-f34-image6.png){width=365}
:::
::::

## その他の条件検索 {#p103-f38}

::: {.dense .methods}
| キーワード | 記述形式（A・Bは項目名） | SQLでの機能 | リポジトリに定義するメソッドの例 |
|---|---|---|---|
| `Or` | `findByAOrB` | `OR` | `List<Product> findByIdOrPrice(int id, int price);` |
| `Like` / `Containing` | `findByALike` / `findByAContaining` | `LIKE`（部分一致など） | `List<Product> findByNameContaining(String name);` |
| `IsNull` | `findByAIsNull` | `IS NULL` | `List<Product> findByPriceIsNull();` |
| `IsNotNull` | `findByAIsNotNull` | `IS NOT NULL` | `List<Product> findByPriceIsNotNull();` |
| `OrderBy` | `findByAOrderByBDesc` | `ORDER BY` 降順 | `List<Product> findByNameOrderByPriceDesc(String name);` |
| `GreaterThan` | `findByAGreaterThan` | `>` | `List<Product> findByPriceGreaterThan(int price);` |
| `LessThan` | `findByALessThan` | `<` | `List<Product> findByPriceLessThan(int price);` |
| `Between` | `findByABetween` | `BETWEEN` | `List<Product> findByPriceBetween(int start, int end);` |
| `Count` | `countByALessThan` | `COUNT` | `int countByPriceLessThan(int price);` |
:::

## 登録処理 {#p105-f39}

- 新しいエンティティに入力値を格納し、`save` を呼び出す
- 自動採番の主キーは設定せず、保存後に戻り値から取得する

```java
@PostMapping("/insert")
public String insertProduct(ProductForm productForm, Model model) {
    Product product = new Product();
    product.setName(productForm.getName());
    product.setPrice(productForm.getPrice());
    product = prodRepo.save(product);
    model.addAttribute("product", product);
    return "product/result";
}
```

::: flow
- [登録前のProduct]{.client} 洗濯乾燥機　60,000円
- [データベース]{.data} 商品番号9を自動採番
- [saveの戻り値]{.server} `product.getId()` は9
:::

## 更新処理 {#p114-f51}

- 登録と同じ `save` を使う。更新時は、対象となる商品のIDを引き継ぐ
- 画面から受け取ったID、商品名、価格をエンティティに設定する

```java
@PostMapping("/update")
public String updateProduct(ProductForm productForm, Model model) {
    Product product = new Product();
    product.setId(productForm.getId());
    product.setName(productForm.getName());
    product.setPrice(productForm.getPrice());
    product = prodRepo.save(product);
    model.addAttribute("product", product);
    return "product/result";
}
```

登録と更新を一つのメソッドで扱う場合は、IDの有無で処理を分ける。

## 削除処理 {#p122-f59}

- `deleteById` に主キーを渡し、対象のデータを削除する
- 継承したメソッドをそのまま使える。戻り値はない

```java
@GetMapping("/delete/{id}")
public String deleteProduct(@PathVariable int id) {
    prodRepo.deleteById(id);
    return "redirect:/product/findAll";
}
```

### 削除後の画面遷移

戻り値に `redirect:` とURLを指定すると、ブラウザーがそのURLを改めて要求する。ここでは削除後の商品一覧を表示する。

## 【参考】Serviceクラスでビジネスロジックを分離 {#p125-f64}

- Controllerは入力の受け取りと画面遷移を担当する
- 複数の画面で使う業務処理をServiceにまとめると、変更箇所を絞れる

### Controllerが業務処理も行う構成

::: flow
- [View]{.view} フォームに入力
- [Controller]{.server} 入力受付と業務処理
- [Repository]{.client} データを操作
- [データベース]{.data} データを保存
:::

### Serviceに業務処理を分ける構成

::: flow
- [View]{.view} フォームに入力
- [Controller]{.server} 入力を受け取る
- [Service]{.model} 業務処理を行う
- [Repository]{.client} データを操作
- [データベース]{.data} データを保存
:::

この教材では、Serviceのインタフェースと実装クラスを用意する。エンティティを扱う具体的な処理は実装クラスに記述する。

## 章のまとめ {#p132-f69}

## 章の概要 {#p135-f01}

## 基礎的なログイン機能の実装 {#p136-f02}

- 社員番号とパスワードの両方が一致するユーザーを検索する

::: dense
| 項目 | 列名 | データ型 | 制約 |
|---|---|---|---|
| 社員番号 | `emp_id` | INT | PRIMARY KEY |
| パスワード | `password` | VARCHAR(15) | NOT NULL |
| 社員名 | `emp_name` | VARCHAR(30) | NOT NULL |
:::

```java
@PostMapping("/login")
public String login(UserForm userForm) {
    User user = userRepo.findByEmpIdAndPassword(
        userForm.getEmpId(), userForm.getPassword());
    if (user == null) {
        return "redirect:/";
    }
    return "main_page";
}
```

一致するユーザーがいなければ、ログイン画面に戻る。

## セッションによるユーザ情報の保持 {#p142-f07}

- Modelの値は主にそのリクエストで使う
- 画面が変わっても同じ利用者の情報を使うには、セッションに格納する

```java
// ログイン成功後、HttpSessionにユーザーを格納
session.setAttribute("userData", user);
```

```html
<p th:text="${session.userData.empName}"></p>
```

:::: columns
::: column
![商品一覧の右上にログイン中の社員名を表示](slide-assets/p142-f07-image6.png){width=590}
:::
::: column
`@SessionAttributes("userData")` を使い、Modelの特定の属性をセッションに保持する方法もある。
:::
::::

## ログイン時の入力チェック {#p148-f12}

- FormクラスのフィールドにValidationのアノテーションを付ける

```java
@Data
public class UserForm {
    @NotNull(message = "社員番号を入力してください")
    private Integer empId;
    @NotBlank(message = "パスワードを入力してください")
    @Size(max = 15, message = "15文字以内で入力してください")
    private String password;
    private String empName;
}
```

:::: columns
::: column
社員番号を空欄にして、パスワードに16文字以上を入力した場合の表示例
:::
::: column
![社員番号とパスワードの入力エラー](slide-assets/p148-f12-image6.png){width=480}
:::
::::

## 【参考】その他のValidationアノテーション {#p157-f18}

::: dense
| アノテーション | 条件 | 対象の例 | 使用例 |
|---|---|---|---|
| `@NotNull` | null以外 | 参照型 | `@NotNull Integer price;` |
| `@NotEmpty` | nullでも空でもない | 文字列、リスト、配列 | `@NotEmpty List<String> items;` |
| `@NotBlank` | 空白以外の文字を含む | 文字列 | `@NotBlank String description;` |
| `@Size` | 長さ・要素数が範囲内 | 文字列、リスト、配列 | `@Size(min=2, max=30) String name;` |
| `@Min` | 最小値以上 | 整数 | `@Min(1000) int price;` |
| `@Max` | 最大値以下 | 整数 | `@Max(10000) int price;` |
| `@Email` | メールアドレスの形式 | 文字列 | `@Email String email;` |
| `@Pattern` | 正規表現に一致 | 文字列 | `@Pattern(regexp="[0-9]+") String zip;` |
| `@Positive` | 正の数 | 数値 | `@Positive int quantity;` |
| `@PositiveOrZero` | 0以上 | 数値 | `@PositiveOrZero int stock;` |
:::

## 【参考】メッセージのカスタマイズ {#p159-f19}

- 入力した文字列を数値や日付に変換できないと、型の不一致が起きる
- `messages.properties` に、利用者に伝わるメッセージを設定する

```properties
typeMismatch.java.lang.Integer=整数を入力してください
typeMismatch.java.lang.Double=小数を入力してください
typeMismatch.java.util.Date=正しい日付を入力してください
```

:::: columns
::: column
![社員番号に文字を入力したときの既定の表示](slide-assets/p159-f19-image6.png){width=540}
:::
::: column
### 社員番号に文字を入力した場合

設定後は、変換エラーの詳細に代わって「整数を入力してください」と表示される。
:::
::::

## 章のまとめ {#p162-f25}

## 章の概要 {#p166-f01}

## Thymeleafの基本構文 {#p167-f02}

- HTMLタグに `th:text` や `th:value` などの属性を追加する
- テンプレートにThymeleafの名前空間を宣言する

```html
<html xmlns:th="http://www.thymeleaf.org">
```

### 商品番号を表のセルに表示する

```html
<td th:text="${product.id}"></td>
```

- `th:text` は式の値を文字列として出力する
- 値に `<script>` のようなタグが含まれていても、その文字をエスケープするため、ブラウザーはタグとして実行しない

## イメージとリンクの動的な生成（th:attr） {#p170-f03}

- `th:each` で商品を順に取り出し、商品ごとのリンク先と画像を指定する
- `th:attr` で複数の属性を指定するときは、カンマで区切る

```html
<tr th:each="product : ${products}">
    <td>
        <a th:attr="href=@{/product/findById/} + ${product.id}"
           th:text="${product.name}"></a>
    </td>
    <td>
        <img th:attr="src=@{/images/product} + ${product.id} + '.png',
                      alt=${product.name}, width=60, height=60">
    </td>
</tr>
```

商品番号1の例では、`/product/findById/1` と `/images/product1.png` になる。

## 条件式による表示制御（th:if） {#p175-f09}

- `th:if` は条件が真のとき、`th:unless` は偽のときに要素を表示する

:::: columns
::: {.column .wide}
### 価格が30000円を超える場合

```html
<td th:if="${product.price > 30000}"
    th:text="${product.price}"
    style="color: red;"></td>
```

### 価格が30000円以下の場合

```html
<td th:unless="${product.price > 30000}"
    th:text="${product.price}"></td>
```
:::
::: column
![50000円の商品の価格だけを赤で表示](slide-assets/p175-f09-image6.png){width=455}
:::
::::

## CSSとJavaScriptの適用 {#p178-f10}

- 静的ファイルは `src/main/resources/static` に配置する

:::: columns
::: {.column .wide}
### CSSの読み込み

`head` 要素の中でスタイルシートを読み込む。

```html
<link rel="stylesheet"
      th:href="@{/css/style.css}">
```

### JavaScriptの読み込み

`</body>` の直前でスクリプトを読み込む。

```html
<script th:src="@{/js/script.js}"></script>
```
:::
::: column
![staticの下にcss、images、jsを配置](slide-assets/p178-f10-image6.png){width=345}
:::
::::

## レイアウト機能 {#p181-f13}

- 共通のテンプレートと各画面で、同じフラグメント名を使う

### 共通レイアウト（layout.html）

```html
<html xmlns:layout="http://www.ultraq.net.nz/thymeleaf/layout">
<body>
    <main layout:fragment="main_content"></main>
</body>
</html>
```

### 各画面のテンプレート

```html
<html xmlns:layout="http://www.ultraq.net.nz/thymeleaf/layout"
      layout:decorate="~{layout}">
<body>
    <main layout:fragment="main_content">画面固有の内容</main>
</body>
</html>
```

## 章のまとめ {#p190-f19}

## 章の概要 {#p194-f01}

## 外部参照を持つエンティティの定義 {#p195-f02}

- 商品とカテゴリの関連をエンティティに定義する
- 一つのカテゴリには複数の商品があり、それぞれの商品は一つのカテゴリに属する

:::: columns
::: column
### 参照先のCategory（1対多）

```java
@OneToMany(mappedBy = "category")
private List<Product> productList;
```

`mappedBy` には、Productクラスでカテゴリを参照するフィールド名を指定する。
:::
::: column
### 参照元のProduct（多対1）

```java
@ManyToOne
@JoinColumn(name = "category_id")
private Category category;
```

`@JoinColumn` には、商品テーブルの外部キーの列名を指定する。
:::
::::

## 外部参照を用いた検索 {#p203-f04}

- 商品のリストを取得すると、各商品の `category` からカテゴリを参照できる

```java
List<Product> list = prodRepo.findAll();
```

| 商品番号 | 商品名 | 価格 | カテゴリ番号 | カテゴリ名 |
|---|---|---|---|---|
| 2 | ゲーミングモニター | 20000 | 1 | テレビ・モニター |
| 3 | ノートパソコン | 50000 | 2 | コンピュータ |
| 4 | 2ドア冷蔵庫 | 50000 | 3 | 冷蔵庫 |
| 5 | コンパクト冷蔵庫 | 15000 | 3 | 冷蔵庫 |

### 商品一覧にカテゴリ名を出力する

```html
<td th:text="${product.category.name}"></td>
```

## 【参考】検索結果のエラーハンドリング {#p208-f06}

- Controllerで商品が見つからなかった場合は、Modelに `null` を格納する

```java
@GetMapping("/findById")
public String showProductById(int id, Model model) {
    Product product = prodRepo.findById(id).orElse(null);
    model.addAttribute("product", product);
    return "product/detail";
}
```

- Viewで検索結果の有無を確認し、商品がない場合は戻り先を案内する

```html
<div th:if="${product == null}">
    <p>商品情報がありません。</p>
    <a th:href="@{/product/}">メニューに戻る</a>
</div>
<div th:unless="${product == null}" th:text="${product.name}"></div>
```

## 外部参照付きのデータ登録 {#p213-f10}

- データベースから取得したカテゴリの一覧を選択肢にする
- 表示にはカテゴリ名を使い、フォームではカテゴリIDを送信する

```html
<select name="categoryId" required>
    <option value="">選択してください</option>
    <option th:each="category : ${categories}"
            th:text="${category.name}" th:value="${category.id}"></option>
</select>
```

```java
@ManyToOne
@JoinColumn(name = "category_id", insertable = false, updatable = false)
private Category category;
@Column(name = "category_id")
private Integer categoryId;
```

保存前に `product.setCategoryId(productForm.getCategoryId());` でIDを移す。

## 複雑なSQL文の操作方法 {#p222-f15}

- 商品名、カテゴリ名、説明、ブランド、SKUのいずれかに「冷蔵」を含む商品を探す
- メソッド名だけで条件を表すと、同じ検索語を何度も渡す必要がある

::: dense
```java
prodRepo.findByNameLikeOrCategoryNameLikeOrDescriptionLikeOrBrandLikeOrSkuLike(
    "%冷蔵%", "%冷蔵%", "%冷蔵%", "%冷蔵%", "%冷蔵%");
```
:::

### JPQLで検索条件を記述する場合

```java
@Query("SELECT p FROM Product p WHERE p.name LIKE %:keyword% " +
       "OR p.category.name LIKE %:keyword% " +
       "OR p.description LIKE %:keyword% " +
       "OR p.brand LIKE %:keyword% OR p.sku LIKE %:keyword%")
List<Product> searchProductsByKeyword(String keyword);
```

呼び出し側は `prodRepo.searchProductsByKeyword("冷蔵")` と書ける。

## JPQLの基本構文 {#p225-f16}

- `@Query` にエンティティ名とフィールド名を使った検索条件を書く
- 名前付きパラメータとメソッドの引数の名前をそろえる

```java
@Query("SELECT p FROM Product p WHERE p.id = :id")
Product findProductById(int id);
```

### 商品名の部分一致と価格の完全一致を組み合わせる例

```java
@Query("SELECT p FROM Product p " +
       "WHERE p.name LIKE %:name% AND p.price = :price")
List<Product> findByNameContainingAndPrice(String name, int price);
```

- `%` は任意の長さの文字列に一致する
- 関連を定義しておけば、`p.category.name` のように参照先を指定できる

## 章のまとめ {#p236-f19}

## 章の概要 {#p240-f01}

## Bootstrapとは {#p241-f02}

- フロントエンドの開発に使うCSSフレームワーク

:::: columns
::: {.column .wide}
### デザインの統一

ボタンや表に共通のクラスを指定すると、画面ごとにスタイルを書かずに見た目をそろえられる。

### 画面サイズに応じた表示

グリッドを使って、画面の幅に合わせて要素の大きさや並びを調整できる。

### クラス名と役割

例えば、`btn` でボタンの基本スタイルを適用し、`btn-primary` で色を指定する。
:::
::: column
![Bootstrap](slide-assets/p241-f02-image6.png){width=350}
:::
::::

## Bootstrapの導入方法 {#p245-f05}

- CDNにはネット接続が必要になる。ローカル配置なら手元で管理できる
- CSSは `head` 内、JavaScriptは `</body>` の直前で読み込む

### CDNから読み込む場合

::: dense
```html
<link rel="stylesheet"
      href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css">
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/js/bootstrap.bundle.min.js">
</script>
```
:::

### ローカルに配置する場合

```html
<link rel="stylesheet" th:href="@{/css/bootstrap.min.css}">
<script th:src="@{/js/bootstrap.bundle.min.js}"></script>
```

## Bootstrapを使ったスタイルの適用 {#p250-f08}

- 用意されたクラスを組み合わせて、文字や背景、ボタンの色を指定する
- 公式サイトでクラス名と表示例を確認できる

:::: columns
::: column
### 同じ色を使う例

| 対象 | クラス名 |
|---|---|
| 文字 | `text-primary` |
| 背景 | `bg-primary` |
| ボタン | `btn btn-primary` |
:::
::: {.column .wide}
![ボタンのスタイルとクラス名の対応](slide-assets/p250-f08-image6.png){width=695}
:::
::::

```html
<button class="btn btn-primary">登録</button>
```

## テーブル {#p262-f20}

- `table` や `thead` にクラスを指定して、行の背景や罫線を変更する
- 幅が足りないときは `table-responsive` で横にスクロールできるようにする

```html
<div class="table-responsive">
    <table class="table table-striped table-bordered
                  table-hover table-sm text-nowrap">
        <thead class="text-center table-dark">...</thead>
        <tbody>...</tbody>
    </table>
</div>
```

![交互に背景色を変えた表と横スクロールバー](slide-assets/p262-f20-image6.png){width=510}

## グリッドシステムを使ったレスポンシブデザイン {#p265-f22}

- コンテナの中に行を作り、その中に列を配置する
- 1行の幅を12等分し、各列に割り当てる幅を `col-` に続けて指定する

```html
<div class="container">
    <div class="row">
        <div class="col-6">Column 1</div>
        <div class="col-3">Column 2</div>
        <div class="col-3">Column 3</div>
    </div><!-- END row -->
</div><!-- END container -->
```

![幅を6、3、3に分けた3列の表示例](slide-assets/p265-f22-image6.png){width=1040}

列の幅の割合は、左から2分の1、4分の1、4分の1になる。

## フォーム {#p272-f27}

- 検索フォームでは、グリッドを使って入力欄とボタンを横に並べられる
- 登録フォームでは、各入力欄に対応するラベルを付ける

| 種類 | クラス名 |
|---|---|
| ラベル | `form-label` |
| テキスト・パスワード | `form-control` |
| ラジオボタン・チェックボックスのまとまり | `form-check`、横並びは `form-check-inline` |
| 選択用の入力欄とラベル | `form-check-input`、`form-check-label` |
| セレクトメニュー | `form-select` |

```html
<label for="department" class="form-label">部署</label>
<select id="department" class="form-select">...</select>
```

## 章のまとめ {#p280-f34}

## 【参考】Spring Initializrで新規プロジェクト作成 {#p286-f08}

- Spring Initializrは、Spring Bootプロジェクトのひな形を生成する
- 作成時に必要なライブラリを選ぶと、依存関係が設定ファイルに追加される

### プロジェクトを作る手順

1. ビルドツールにMavenを選び、Javaのバージョンを設定する
2. プロジェクト名、グループ、パッケージ名を入力する
3. Spring Web、Thymeleaf、Lombokなどの依存関係を追加する
4. 生成したプロジェクトをEclipseに取り込む

選択できるSpring Bootのバージョンは時期によって変わる。実習では配布プロジェクトのバージョンを確認する。
