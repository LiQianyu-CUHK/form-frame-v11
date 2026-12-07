"use strict";
// This adapter only reads published JSON. There is no remote writing service.
(() => {
  async function load(path) {
    const response = await fetch(new URL(path, document.baseURI));
    if (!response.ok) throw new Error(`Saved data unavailable (${response.status})`);
    return response.json();
  }
  let bootstrap, graphIndex;
  window.PagesAPI = async (path, body) => {
    const url = new URL(path, 'https://static.invalid');
    if (url.pathname === '/api/bootstrap') return bootstrap ||= await load('./data/bootstrap.json');
    if (url.pathname === '/api/graph') {
      graphIndex ||= await load('./data/graph_index.json');
      const file = graphIndex[url.searchParams.get('video_id')];
      if (!file) throw new Error('Unknown archived video');
      return load('./data/' + file);
    }
    if (url.pathname === '/api/options') return load('./data/worked-options.json');
    if (url.pathname === '/api/sensitivity') {
      const d = await window.PagesAPI('/api/bootstrap');
      if (body.video_id !== d.sensitivity.reference.video_id || !d.sensitivity.pacing_options.includes(body.pacing)) throw new Error('Only the archived comparison is available.');
      const result = structuredClone(d.sensitivity.example);
      if (body.pacing === d.sensitivity.original_pacing) {
        result.modified_inputs = structuredClone(result.original_inputs);
        result.modified_score = result.original_score;
        result.score_delta = 0;
        result.member_scores.modified = structuredClone(result.member_scores.original);
        result.consistency.changed_encoded_columns = [];
        result.consistency.changed_node_rows = [];
      }
      result.publication = 'Archived fixed-graph comparison; no inference was run for this visit.';
      return result;
    }
    throw new Error('New generation and live inference are unavailable on GitHub Pages.');
  };
  FF.savedExample = key => {
    if (!['breakfast', 'older', 'repair'].includes(key)) throw new Error('Unknown example');
    return load('./data/examples/' + key + '.json');
  };
  Object.assign(FF.copy, {
    navStudio:['Creative examples','创意示例','創意示例'],
    heroTitle:['Research you can explore.\nIdeas you can inspect.','探索研究依据，\n看见创意如何成形。','探索研究依據，\n看見創意如何成形。'],
    heroIntro:['Explore three saved fictional briefs, compare their creative directions, and inspect the storyboards and evidence behind them.','从三个已保存的虚构需求出发，比较创意方向，查看五格分镜及其研究依据。','從三個已儲存的虛構需求出發，比較創意方向，查看五格分鏡及其研究依據。'],
    heroNote:['Public research demonstration. Saved examples only; no new brief generation or live GNN inference.','公开研究展示版：体验已保存示例，暂不提供新需求生成或实时 GNN 推理。','公開研究展示版：體驗已儲存示例，暫不提供新需求產生或即時 GNN 推理。'],
    start:['Choose a saved example','选择创意示例','選擇創意示例'],
    example:['Explore the breakfast example','查看早餐店示例','查看早餐店示例'],
    savedExamples:['Saved creative examples','已保存创意示例','已儲存創意示例'],
    chooseExample:['One product. Different audiences.\nDifferent creative decisions.','不同受众与任务，\n怎样改变创意表达？','不同受眾與任務，\n怎樣改變創意表達？'],
    exampleBoundary:['These fictional briefs and drafts were prepared with the local v11 writing model. They are fixed examples, not responses generated for your input. Compare the ideas, inspect sources, and export a draft for discussion.','这些虚构需求与草案由本地 v11 写作模型提前完成，属于固定示例，不是根据访客输入生成的结果。你可以比较方向、检查证据，并导出草案用于讨论。','這些虛構需求與草案由本機 v11 寫作模型預先完成，屬於固定示例，並非根據訪客輸入產生的結果。你可以比較方向、檢查證據，並匯出草案作討論。'],
    sampleBreakfastText:['15 seconds · Commuters · Explain phone pre-order and counter collection.','15 秒 · 通勤者 · 说明手机提前下单与柜台取餐。','15 秒 · 通勤者 · 說明手機提前下單與櫃台取餐。'],
    sampleOlderText:['30 seconds · First-time older users · The same product with a slower, clearer step-by-step task.','30 秒 · 首次使用的银发顾客 · 同一产品，更从容地说明操作步骤。','30 秒 · 首次使用的銀髮顧客 · 同一產品，更從容地說明操作步驟。'],
    sampleRepairText:['20 seconds · Households · Explain an inspection request without implying a confirmed appointment.','20 秒 · 家庭用户 · 说明检查申请，分清提交申请与确认预约。','20 秒 · 家庭使用者 · 說明檢查申請，分清提交申請與確認預約。'],
    openExample:['Open saved example','打开已保存示例','開啟已儲存示例'],
    edit:['Choose another example','选择其他示例','選擇其他示例'],
    savedDraft:['Previously saved fictional draft','预先保存的虚构草案','預先儲存的虛構草案'],
    translationBoundary:['No saved translation for this example; the original draft remains visible.','本示例没有该语言的已保存译稿，文案保留原文。','本示例沒有該語言的已儲存譯稿，文案保留原文。'],
    compareIntro:['Compare two saved narrative directions and inspect the basis for each. Creative proposals are distinct from historical GNN predictions.','比较两种已保存的叙事方向，并检查各自依据。创意提案与历史 GNN 预测属于不同层次的判断。','比較兩種已儲存的敘事方向，並檢查各自依據。創意提案與歷史 GNN 預測屬於不同層次的判斷。'],
    howA:['Choose a task','选择一个任务','選擇一個任務'],
    howAT:['Read one of three saved fictional briefs and its confirmed facts.','阅读三个虚构示例之一，了解产品事实与制作限制。','閱讀三個虛構示例之一，了解產品事實與製作限制。'],
    howB:['Compare two saved ideas','比较两个已有方向','比較兩個已有方向'],
    howBT:['Inspect how audience and communication tasks affect the proposed execution.','观察受众与沟通任务如何影响拟议表达方式。','觀察受眾與溝通任務如何影響擬議表達方式。'],
    howC:['Inspect and take away','检查依据，带走草案','檢查依據，帶走草案'],
    howCT:['Explore evidence, production and testing plans, then download the saved storyboard.','检查证据、制作及验证计划，下载已有分镜草案。','檢查證據、製作及驗證計劃，下載已有分鏡草案。'],
    localWriter:['Original local writing model','原本地写作模型','原本機寫作模型'],
    runModel:['View saved comparison','查看已保存比较','查看已儲存比較'],
    running:['Loading archived result…','读取已归档结果……','讀取已歸檔結果……'],
    archivedComparison:['This page displays a previously computed GNN pacing-feature comparison. Clicking does not run the model. The historical graph remains fixed; the score change is not a measured improvement or a forecast for a new script.','本页展示此前已计算的 GNN 节奏特征比较，点击不会运行模型。历史图结构保持固定，分数变化不是实测提升，也不是新脚本的效果预测。','本頁展示先前已計算的 GNN 節奏特徵比較，點擊不會執行模型。歷史圖結構保持固定，分數變化並非實測提升，也不是新腳本的效果預測。'],
    gnnCaseNote:['Inspect the archived historical prediction, actual response and saved pacing comparison. New scripts have not been encoded or scored, and this static edition runs no model.','检查历史预测、实际反应与已保存的节奏比较。新脚本没有编码或评分，本展示版不运行模型。','檢查歷史預測、實際反應與已儲存的節奏比較。新腳本沒有編碼或評分，本展示版不執行模型。'],
    publicMode:['GitHub Pages · Research showcase','GitHub Pages · 研究展示版','GitHub Pages · 研究展示版'],
    publicNote:['Saved examples and archived results. No new generation or live inference.','已保存示例与归档结果；暂不提供新需求生成或实时推理。','已儲存示例與歸檔結果；暫不提供新需求產生或即時推理。'],
  });
  window.PagesBanner = () => `<aside class="public-mode" role="note"><strong>${FF.t('publicMode')}</strong><span>${FF.t('publicNote')}</span></aside>`;
})();
