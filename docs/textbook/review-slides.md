## コースの目標 {#p009-f01}

- Spring Bootの基本概念を説明できる
- MVCパターンに基づいたWebアプリケーションの作成ができる
- Spring Data JPAを用いて、SQLを使わずに[データベースの操作ができる]{.term}
- Validationライブラリを用いて、入力チェック機能が実装できる
- Thymeleafのタグを用いて、動的なページテンプレートが作成できる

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
| **Count** | `CountBy[フィールド名] [条件]` | 集合関数COUNT | `int countByPriceLessThan(int price);` |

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
