---
title: "辨析|了解你的客户(KYC)、客户尽职调查(CDD)与客户身份识别(IIC)"
source: "https://zhuanlan.zhihu.com/p/672153325"
author:
  - "[[鲍栋杰Don​]]"
published:
created: 2026-08-26
description: "标题中的三个概念，是反洗钱领域的常见用词，但三者的定义、区别及联系是经常被提及、同时也是较难界定的问题。本文以印度Cashfree1的KYC步骤图为分析基础，尝试进一步辨析这三个概念，仅供参考。 辨析三个概念的…"
tags:
  - "clippings"
---
[收录于 · 鲍师傅的自留地](https://www.zhihu.com/column/c_1516457653635571713)

12 人赞同了该文章

标题中的三个概念，是反洗钱领域的常见用词，但三者的定义、区别及联系是经常被提及、同时也是较难界定的问题。本文以印度 [Cashfree](https://zhida.zhihu.com/search?content_id=237497081&content_type=Article&match_order=1&q=Cashfree&zd_token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJ6aGlkYV9zZXJ2ZXIiLCJleHAiOjE3ODc4OTc5NDAsInEiOiJDYXNoZnJlZSIsInpoaWRhX3NvdXJjZSI6ImVudGl0eSIsImNvbnRlbnRfaWQiOjIzNzQ5NzA4MSwiY29udGVudF90eXBlIjoiQXJ0aWNsZSIsIm1hdGNoX29yZGVyIjoxLCJ6ZF90b2tlbiI6bnVsbH0.IYo28DdPsWfhTug1492y8SAx94hzjm2vgofeojSW5yA&zhida_source=entity) 1的KYC步骤图为 [分析基础](https://zhida.zhihu.com/search?content_id=237497081&content_type=Article&match_order=1&q=%E5%88%86%E6%9E%90%E5%9F%BA%E7%A1%80&zd_token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJ6aGlkYV9zZXJ2ZXIiLCJleHAiOjE3ODc4OTc5NDAsInEiOiLliIbmnpDln7rnoYAiLCJ6aGlkYV9zb3VyY2UiOiJlbnRpdHkiLCJjb250ZW50X2lkIjoyMzc0OTcwODEsImNvbnRlbnRfdHlwZSI6IkFydGljbGUiLCJtYXRjaF9vcmRlciI6MSwiemRfdG9rZW4iOm51bGx9.ccr6COZ5oEUPiASEpoSuwLF1riIf2Ukhz1VbDbFLU6M&zhida_source=entity) ，尝试进一步辨析这三个概念，仅供参考。

辨析三个概念的意义所在？结合下文分析，业务流程中的操作节点细化，有利于进一步明确各个节点的侧重与分工。更进一步来说，从 **客户的准入** 、到 **账户的启用** 、再到 **启用后的 [客户管理](https://zhida.zhihu.com/search?content_id=237497081&content_type=Article&match_order=1&q=%E5%AE%A2%E6%88%B7%E7%AE%A1%E7%90%86&zd_token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJ6aGlkYV9zZXJ2ZXIiLCJleHAiOjE3ODc4OTc5NDAsInEiOiLlrqLmiLfnrqHnkIYiLCJ6aGlkYV9zb3VyY2UiOiJlbnRpdHkiLCJjb250ZW50X2lkIjoyMzc0OTcwODEsImNvbnRlbnRfdHlwZSI6IkFydGljbGUiLCJtYXRjaF9vcmRlciI6MSwiemRfdG9rZW4iOm51bGx9.VCvZh8O8IErRdcDo8U74qeUvTiqHQvaXVhI_8xpBgmA&zhida_source=entity)** ，每个节点的前后、所对应动作内容与侧重各不相同，可实现的风险控制效果也不同。

**精细化管理，源自精细化的流程节点。**

· KYC，Know Your Customer，中文翻译为“了解你的客户”。

· [CDD](https://zhida.zhihu.com/search?content_id=237497081&content_type=Article&match_order=1&q=CDD&zd_token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJ6aGlkYV9zZXJ2ZXIiLCJleHAiOjE3ODc4OTc5NDAsInEiOiJDREQiLCJ6aGlkYV9zb3VyY2UiOiJlbnRpdHkiLCJjb250ZW50X2lkIjoyMzc0OTcwODEsImNvbnRlbnRfdHlwZSI6IkFydGljbGUiLCJtYXRjaF9vcmRlciI6MSwiemRfdG9rZW4iOm51bGx9.WBJPRaIw6sh3q7fZOVzH8lAZpT90HuUvF7kkqatKsn0&zhida_source=entity) ，Customer Due Diligence，中文翻译为“ [客户尽职调查](https://zhida.zhihu.com/search?content_id=237497081&content_type=Article&match_order=1&q=%E5%AE%A2%E6%88%B7%E5%B0%BD%E8%81%8C%E8%B0%83%E6%9F%A5&zd_token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJ6aGlkYV9zZXJ2ZXIiLCJleHAiOjE3ODc4OTc5NDAsInEiOiLlrqLmiLflsL3ogYzosIPmn6UiLCJ6aGlkYV9zb3VyY2UiOiJlbnRpdHkiLCJjb250ZW50X2lkIjoyMzc0OTcwODEsImNvbnRlbnRfdHlwZSI6IkFydGljbGUiLCJtYXRjaF9vcmRlciI6MSwiemRfdG9rZW4iOm51bGx9.dCUvTgcKxk6vJsgxCtOP2oX07qULS31SqG-lRnLTh_c&zhida_source=entity) ”。

· 客户身份识别，在 [FATF](https://zhida.zhihu.com/search?content_id=237497081&content_type=Article&match_order=1&q=FATF&zd_token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJ6aGlkYV9zZXJ2ZXIiLCJleHAiOjE3ODc4OTc5NDAsInEiOiJGQVRGIiwiemhpZGFfc291cmNlIjoiZW50aXR5IiwiY29udGVudF9pZCI6MjM3NDk3MDgxLCJjb250ZW50X3R5cGUiOiJBcnRpY2xlIiwibWF0Y2hfb3JkZXIiOjEsInpkX3Rva2VuIjpudWxsfQ.vD5z6RvWTBSc9GrtiZOKvAXr-4EFUu0OY_R7ny3L1JM&zhida_source=entity) 《40项建议》建议10《客户尽职调查》释义中，客户身份识别的完整说法是“ **Identify and Verify the Identity of Customer** ”。结合中文常见的“客户身份识别”一词，为了统一且方便表述，以下简称 [IIC](https://zhida.zhihu.com/search?content_id=237497081&content_type=Article&match_order=1&q=IIC&zd_token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJ6aGlkYV9zZXJ2ZXIiLCJleHAiOjE3ODc4OTc5NDAsInEiOiJJSUMiLCJ6aGlkYV9zb3VyY2UiOiJlbnRpdHkiLCJjb250ZW50X2lkIjoyMzc0OTcwODEsImNvbnRlbnRfdHlwZSI6IkFydGljbGUiLCJtYXRjaF9vcmRlciI6MSwiemRfdG9rZW4iOm51bGx9.VxkiNLcKxIC4xtUO93jNF4qnKaE6Rs82RkRqzjN1ZD8&zhida_source=entity) 。

## 一、结论

### 1、定义

**从概念的主次角度，了解你的客户（KYC）是“主概念”，客户身份识别（IIC）、客户尽职调查（CDD）是主概念下的“子概念”。**

以客户为中心，将“了解你的客户”按业务节点（①准入前、②准入后/启用前、③启用后）划分，客户身份识别、客户尽职调查（ **强化/简化/持续** ）体现在不同的业务节点中。

### 2、区别

了解你的客户，准确地说，这是一项完整的业务（法规中或称为“原则”）。该业务包含所需要执行的动作，分别为 **“客户身份识别”与“客户尽职调查”** 。

### 3、联系

从客户出发，身份识别，侧重对客户基本信息的识别与核验。客户身份识别是客户尽职调查的基础。

从风险出发，尽职调查，侧重对不同风险客户的检查与评估。客户尽职调查下的“持续尽职调查”，同时可用于更新客户身份识别的信息（如身份基本信息）。

下文为了表述方便，统一用KYC、IIC和CDD分别指代了解你的客户、客户身份识别和客户尽职调查。

**二、分析**

### 1、业务背景分析

KYC与IIC，这两者常被同时放在一起使用。法规中常见的表达方式是，“客户身份识别”条款前明确需“了解你的客户”，相关法规梳理附后。

CDD，自2022年1月《金融机构客户尽职调查和客户身份资料及交易记录保存管理办法》（〔2022〕1号令，暂缓施行）发布后，业内趋向于用“客户尽职调查”一词取代原“客户身份识别”。

### 2、节点内容分析

### 节点1、准入（OnBoarding）

下图为Cashfree公司官网的商户KYC步骤图

![](https://picx.zhimg.com/v2-7d013534dc90e974ef51fa69b174d71d_1440w.jpg)

左侧原图来自：Onboarding Merchants on PSPs: Complete KYC Steps Explained (cashfree.com)

上图描述了从商户的准入前检查开始、到商户准入后的程序和节点。IIC与CDD的边界，体现在“ **OnBoarding** ”这条红线。在商户“准入后、启用前”，需执行尽职调查的检查动作（红框1），这里视不同商户的背景，可采取强化（或简化）的尽职调查措施。

> *OnBoarding，按业务用语的场景、将其翻译为“准入”。这里并不是指向新员工入职的场景，因此翻译为“入职”显然不恰当。*

简言之，IIC侧重的是商户准入前、身份基本信息的识别与核验（如个人证件、商户证件等的识别及核验），而CDD强调在准入后、某些特例场景下（如命中PEP等风险特征时）需采取的强化（或简化，视不同情形）尽职调查措施。

### 节点2、启用（Activation）

*Activation，同样按业务用语的语境、将其翻译为“启用”。也可根据不同语境翻译，这里仅是方便业务人员理解，给出的翻译参考。*

在商户账户启用后，将依次执行“①持续尽职调查→②交易监控→③记录保存和内部管理→④定期更新KYC/风险概况”。

这里的“持续尽职调查”，比如，商户网站信息的变化等预警潜在的欺诈行为、此时将触发持续尽职调查。而最后的“定期更新KYC/风险概况”，比如，根据不同风险程度的商户采取不同期限的身份信息更新动作。

> 参考  
> 1、印度金融 [情报机构](https://zhida.zhihu.com/search?content_id=237497081&content_type=Article&match_order=1&q=%E6%83%85%E6%8A%A5%E6%9C%BA%E6%9E%84&zd_token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJ6aGlkYV9zZXJ2ZXIiLCJleHAiOjE3ODc4OTc5NDAsInEiOiLmg4XmiqXmnLrmnoQiLCJ6aGlkYV9zb3VyY2UiOiJlbnRpdHkiLCJjb250ZW50X2lkIjoyMzc0OTcwODEsImNvbnRlbnRfdHlwZSI6IkFydGljbGUiLCJtYXRjaF9vcmRlciI6MSwiemRfdG9rZW4iOm51bGx9.LpGowSDte_1-WCu_GMOZOUE5mj53rc-JEMvqbkvqOj0&zhida_source=entity) [enterslice.com/financia](https://link.zhihu.com/?target=https%3A//enterslice.com/financial-intelligence-unit-india)  
> 2、FIU-IND Reporting\_ [enterslice.com/learning](https://link.zhihu.com/?target=https%3A//enterslice.com/learning/fiu-ind-reporting/)  
> 3、FATF《40项建议》（2023年2月更新）第64页

发布于 2023-12-14 10:23・上海・信息来源于 官方网站

赞同 12