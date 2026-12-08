# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：Plan: 36 to add, 0 to change, 0 to destroy.
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
# aws_lambda_function.chat will be created
  + resource "aws_lambda_function" "chat" {
      + architectures                  = (known after apply)
      + arn                            = (known after apply)
      + code_sha256                    = (known after apply)
      + filename                       = "./.build/chat_lambda.zip"
      + function_name                  = "simplechat-chat"
      + handler                        = "index.lambda_handler"
      + id                             = (known after apply)
      + invoke_arn                     = (known after apply)
      + last_modified                  = (known after apply)
      + memory_size                    = 128
      + package_type                   = "Zip"
      + publish                        = false
      + qualified_arn                  = (known after apply)
      + qualified_invoke_arn           = (known after apply)
      + region                         = "us-east-1"
      + reserved_concurrent_executions = -1
      + response_streaming_invoke_arn  = (known after apply)
      + role                           = (known after apply)
      + runtime                        = "python3.14"
      + signing_job_arn                = (known after apply)
      + signing_profile_version_arn    = (known after apply)
      + skip_destroy                   = false
      + source_code_hash               = "97za2F2JQ5p2DkQFhVZZKgsRebHPG5rElraaqnXIPoM="
      + source_code_size               = (known after apply)
      + tags_all                       = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + timeout                        = 30
      + version                        = (known after apply)

      + environment {
          + variables = {
              + "MODEL_ID"                = "us.amazon.nova-lite-v1:0"
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }
```

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`：E3ATBRHAARU0K9
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-07T08:50:05.939000+00:00 2026/12/07/[$LATEST]cf8ab76bfeb648c48315fba325be337a Using model: us.amazon.nova-lite-v1:0
2026-12-07T08:50:06.955000+00:00 2026/12/07/[$LATEST]cf8ab76bfeb648c48315fba325be337a Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！今日はどんなお手伝いが必要ですか？質問があれば、いつでもどうぞ。😊"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 2, "outputTokens": 23, "totalTokens": 25, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-07T08:50:06.977000+00:00 2026/12/07/[$LATEST]cf8ab76bfeb648c48315fba325be337a REPORT RequestId: 66ef3f59-a50c-46d1-9b37-54d4c79cd37a     Duration: 2752.57 ms     Billed Duration: 3019 ms        Memory Size: 128 MB      Max Memory Used: 90 MB  Init Duration: 265.96 ms
2026-12-07T08:50:31.409000+00:00 2026/12/07/[$LATEST]cf8ab76bfeb648c48315fba325be337a Using model: us.amazon.nova-lite-v1:0
2026-12-07T08:50:33.131000+00:00 2026/12/07/[$LATEST]cf8ab76bfeb648c48315fba325be337a Bedrock response: {"output": {"message": {"content": [{"text": "LLMとは「Large Language Model（ラージ・ランゲージ・モデル）」の略で、人工知能の一種です。以下に主な特徴をまとめました：\n\n1. **大規模なデータセット**：膨大な量のテキストデータを学習して、自然言語を理解し生成することができます。\n\n2. **文脈理解**：会話の文脈を理解し、それに応じた応答を生成することができます。\n\n3. **タスク多様性**：翻訳、要約、テキスト生成、質問応答など、幅広いタスクに対応できます。\n\n4. **学習能力**：継続的に学習し、新しい情報やスキルを習得することができます。\n\n例えば、私のようなAIアシスタントも、LLMを利用して情報を提供し、質問に答えたり、文章を生成したりしています。LLMは、自然言語処理の分野で非常に重要な役割を果たしています。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 32, "outputTokens": 219, "totalTokens": 251, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-07T08:50:33.136000+00:00 2026/12/07/[$LATEST]cf8ab76bfeb648c48315fba325be337a REPORT RequestId: 5edae11c-9877-4e80-94aa-dfdfb3d7960c     Duration: 1727.63 ms     Billed Duration: 1728 ms        Memory Size: 128 MB      Max Memory Used: 90 MB
2026-12-07T08:50:48.927000+00:00 2026/12/07/[$LATEST]cf8ab76bfeb648c48315fba325be337a Using model: us.amazon.nova-lite-v1:0
2026-12-07T08:50:50.150000+00:00 2026/12/07/[$LATEST]cf8ab76bfeb648c48315fba325be337a Bedrock response: {"output": {"message": {"content": [{"text": "もちろんです！以下は、Pythonで「Hello, World!」をコンソールに出力する簡単なコード例です：\n\n```python\n# これはPythonプログラムの例です\n# コンソールに出力するテキストを定義\nmessage = \"Hello, World!\"\n\n# 定義したメッセージをコンソールに出力\nprint(message)\n```\n\nこのコードは、Pythonの基本的な構文を示しています。`print()`関数は、括弧内のテキストをコンソールに出力します。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 263, "outputTokens": 120, "totalTokens": 383, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-07T08:50:50.152000+00:00 2026/12/07/[$LATEST]cf8ab76bfeb648c48315fba325be337a REPORT RequestId: 9dd43712-b5e3-4967-9a04-37def94a190f     Duration: 1224.90 ms     Billed Duration: 1225 ms        Memory Size: 128 MB      Max Memory Used: 90 MB
```

- 気づき・疑問：以前の講義でもあったように入力トークン数がチャットを繰り返すほどに増えていく。メモリー使用量はどの返答でも変化ない。"role": "assistant"と表示されており、assistant以外にどんな表示があるのか気になる。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：発展1
- やったこと：geminiAPIを使用してLLMの接続先の変更
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - 動作：2026-12-07の実行で、モデルはus.amazon.nova-lite-v1:0、3チャット目の入力トークン数は263、出力トークン数は120、実行時間は数秒だった。
  - 公開範囲：私のみ
  - 構成：
    - 画面配信：CloudFront（`aws_cloudfront_distribution.website`）
    - 画面ファイルの保存：S3（`aws_s3_bucket.website`、`aws_s3_object.*`）。公開アクセスを制限する設定もある（`aws_s3_bucket_public_access_block.website` など）
    - 利用者の認証：Cognito（`aws_cognito_user_pool.chatbot`、`aws_cognito_user_pool_client.chatbot`、`aws_cognito_user.allowed[0]`）
    - APIの入口・認証：API Gateway（`aws_api_gateway_rest_api.chatbot`、`aws_api_gateway_authorizer.cognito`、`aws_api_gateway_stage.prod` など）
    - アプリ処理：Lambda（`aws_lambda_function.chat`）。API Gatewayから呼び出す権限は `aws_lambda_permission.api_gateway`
    - 回答生成：LambdaからBedrockを呼び出す権限は `aws_iam_role_policy.chat_lambda_bedrock`
    - ログ：CloudWatch Logs（`aws_cloudwatch_log_group.chat_lambda`）
  - 月額試算：
    利用者 1 人 × 1 日 5 回 × 10 日 = 50 回
    入力 ... $0.00006 / 1,000トークン, 出力 ... $0.00024 / 1,000トークン
    1リクエストあたり 入力300トークン・出力200トークン と仮定すると、
    入力 ... 300 × 50 = 15,000トークン	$0.0009
    出力 ... 200 × 50 = 10,000トークン	$0.0024
    合計 ... 約 $0.0033（約0.5円）(1ドル160円換算)
- AI ツールを使った箇所と、自分で確かめた範囲：構成の入力をまとめてもらった。それ以外は自分でコードの出力を確認し、また、AIがまとめた構成の正しさも確認した。
- 気づき・疑問：月額試算の結果、回数が少ないとはいえ、スマホの充電量より安い金額となって驚いた。

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：us.amazon.nova-micro-v1:0 これはLiteより軽量で速く安価なモデル。安いモデルでは具体的にどういうところで変化があるのか、気になった。
- plan の差分（最後の行と、変わるリソース）：Plan: 0 to add, 1 to change, 0 to destroy.がどちらも表示され、モデル変更後はChanges to Outputs:
  ~ model_id                   = "us.amazon.nova-lite-v1:0" -> "us.amazon.nova-micro-v1:0"
が表示された。
- 変更の前後の結果（同じ質問での違い）：
  - Lite：入力トークン数は2・44・264、出力トークン数は34・208・358、実行時間は約2657・1637・2791 ms
  - Micro：入力トークン数は2・31・342、出力トークン数は22・299・397、実行時間は約572・1304・1649 ms
  - 3回のチャットの平均実行時間はLiteが約2362 ms、Microが約1175 msで、Microのほうが短かった。出力トークン数は質問ごとに異なり、常にMicroのほうが少ないわけではなかった。
  - 最大メモリ使用量は、どちらも同じだった。
- 戻し方と、戻した結果：Changes to Outputs:
  ~ model_id                   = "us.amazon.nova-micro-v1:0" -> "us.amazon.nova-lite-v1:0"

### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：Gemini API gemini-3.5-flash-lite
- API の仕様（認証・リクエストとレスポンスの形）：
  - 認証:HTTPヘッダー `x-goog-api-key`
  - リクエスト:`{"contents":[{"role":"user","parts":[{"text":"~"}]}]}`
  - レスポンス:`candidates[0].content.parts[0].text` 
- API キーの渡し方：aws secretsmanager create-secret --name simplechat/gemini-api-key --secret-string "$GEMINI_API_KEY"を使用
- 観測した失敗と、その原因・修正の根拠：失敗なし
- 動作の結果（Lambda のログなど）：入力トークン数は2・19・534、出力トークン数は11・508・318、実行時間は約2965・8697・2065 ms
  - 二番目の質問である「LLMとは？」の回答はMAX_TOKENに達し、途中で終了した。
  - 実装編と比較すると、二番目の質問で特に実行時間と出力トークン数が多い結果となった。
- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：発展1で終了

### 発展2 の記録

<!-- 発展2 まで進んだら書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます。plan は STEP 3 の手順 5 のコマンドの結果から貼ります）。 -->

- 2-1 判断の基準（Green を出す前に決めたもの）：
- 2-1 Green の変更：
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：
- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：
- 2-1 切り替えたか、切り戻したか、その理由：
- 2-1 切り戻しにかかった時間：
- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：
- 2-2 使った AI と、指示（貼り付け）：
- 2-2 ① デプロイの報告と、自分の判断：
- 2-2 ② カナリアの状況の報告と、自分の判断：
- 2-2 ③ 切り替えの報告と、自分の判断：
- 2-2 AI の誤り・ルールに反した動き、自分で行った 2-1 との違い：

## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：済
- `terraform destroy` の最後の行：Destroy complete! Resources: 37 destroyed.
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：バケット simplechat-tfstate-**-us-east-1 を削除しました。
