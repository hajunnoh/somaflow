// ============================================================================
// [소마플로우 운영자 설정] 1:1 방문 상담 신청 — 구글 스프레드시트 & 이메일 실시간 알림 연동
// ----------------------------------------------------------------------------
// 구글 스프레드시트(Apps Script)에서 발급받은 [웹 앱 URL]을 아래 큰따옴표 안에 붙여넣으세요.
// (자세한 3분 설정법은 프로젝트 내 google_apps_script.js 또는 PDF 운영가이드를 참고하세요)
// 예시: const GOOGLE_SCRIPT_URL = "https://script.google.com/macros/s/AKfycbx.../exec";
// ============================================================================
const GOOGLE_SCRIPT_URL = "https://script.google.com/macros/s/AKfycbxhKE1Tto00QFRODv20BmcAwPK3AL8pHADFRUy4Ihy6DLxy6Vsj2e4Bb8aUaRCaKiSUJw/exec";

function escapeHtml(value) {
  return String(value)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

// 한 페이지였을 때 공유된 옛 주소(예: somaflow.kr/#faq)를 새 페이지로 연결합니다.
const OLD_SECTION_LINKS = {
  about: '/about/',
  director: '/coach/',
  philosophy: '/method/',
  'five-flow': '/method/#five-flow',
  programs: '/programs/',
  facility: '/studio/',
  process: '/guide/',
  location: '/location/',
  faq: '/guide/#faq',
  contact: '/contact/'
};

function initSomaflow() {
  if (window.location.pathname === '/') {
    const id = window.location.hash.slice(1);
    if (Object.hasOwn(OLD_SECTION_LINKS, id)) {
      window.location.replace(OLD_SECTION_LINKS[id]);
      return;
    }
  }

  if (window.__somaflowInitialized) return;
  window.__somaflowInitialized = true;

  // 1. Initialize Icons
  if (window.lucide) {
    try {
      window.lucide.createIcons();
    } catch (err) {
      console.warn('Lucide icon init skipped:', err);
    }
  }

  // 2. Header Scroll Effect
  const header = document.querySelector('.site-header');
  if (header) {
    window.addEventListener('scroll', () => {
      if (window.scrollY > 40) {
        header.classList.add('scrolled');
      } else {
        header.classList.remove('scrolled');
      }
    });
  }

  // 3. Mobile Navigation Drawer
  const mobileToggle = document.querySelector('.mobile-toggle');
  const mobileDrawer = document.querySelector('.mobile-drawer');
  const drawerClose = document.querySelector('.drawer-close');
  const mobileLinks = document.querySelectorAll('.mobile-drawer a');

  // 키보드로 열고 닫을 때만 선택 위치를 옮깁니다. (손가락으로 누르면 e.detail이 1 이상)
  function openDrawer(e) {
    if (!mobileDrawer) return;
    mobileDrawer.classList.add('active');
    document.body.style.overflow = 'hidden';
    if (mobileToggle) mobileToggle.setAttribute('aria-expanded', 'true');
    if (drawerClose && e && e.detail === 0) drawerClose.focus({ preventScroll: true });
  }

  function closeDrawer(e) {
    if (!mobileDrawer || !mobileDrawer.classList.contains('active')) return;
    mobileDrawer.classList.remove('active');
    document.body.style.overflow = '';
    if (mobileToggle) {
      mobileToggle.setAttribute('aria-expanded', 'false');
      if (e && (e.type === 'keydown' || e.detail === 0)) mobileToggle.focus({ preventScroll: true });
    }
  }

  if (mobileToggle) {
    mobileToggle.setAttribute('aria-expanded', 'false');
    mobileToggle.addEventListener('click', openDrawer);
  }
  if (drawerClose) drawerClose.addEventListener('click', closeDrawer);
  if (mobileDrawer) {
    mobileDrawer.addEventListener('click', (e) => {
      if (e.target === mobileDrawer) closeDrawer();
    });
  }
  mobileLinks.forEach(link => {
    link.addEventListener('click', closeDrawer);
  });

  // 4. Program Tabs
  const tabBtns = document.querySelectorAll('.tab-btn');
  const tabPanels = document.querySelectorAll('.program-card-detail');

  tabBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      const targetId = btn.getAttribute('data-tab');

      tabBtns.forEach(b => b.classList.remove('active'));
      tabPanels.forEach(p => p.classList.remove('active'));

      btn.classList.add('active');
      const targetPanel = document.getElementById(targetId);
      if (targetPanel) {
        targetPanel.classList.add('active');
        if (window.lucide) {
          try { window.lucide.createIcons(); } catch (_) {}
        }
      }
    });
  });

  // /programs/#program-2 처럼 주소에 탭이 지정되면 해당 탭을 열어 보여줍니다.
  function openTabFromHash() {
    const id = window.location.hash.slice(1);
    const btn = id && document.querySelector(`.tab-btn[data-tab="${CSS.escape(id)}"]`);
    if (!btn) return;
    btn.click();
    document.querySelector('.programs-tabs-nav').scrollIntoView({ behavior: 'instant' });
  }
  openTabFromHash();
  window.addEventListener('hashchange', openTabFromHash);

  // 질문으로 찾기: 적은 말이 들어 있는 질문만 남깁니다. 여러 말을 띄어 적으면 모두 들어 있는 질문을 찾고, 없으면 하나라도 들어 있는 질문을 모읍니다.
  const finder = document.querySelector('.q-find');
  if (finder) {
    const box = finder.querySelector('input');
    const status = finder.querySelector('[role="status"]');
    const plain = value => value.toLowerCase().replace(/\s+/g, '');
    const topics = [...document.querySelectorAll('.q-topic')].map(topic => ({
      topic,
      about: plain(topic.querySelector('h3').textContent + topic.dataset.words),
      items: [...topic.querySelectorAll('li')].map(item => ({ item, says: plain(item.textContent) })),
    }));
    const jumps = document.querySelectorAll('.notes-jump a');
    // '무릎이'라고 적어도 '무릎'이 들어 있는 질문을 찾습니다.
    const has = (says, word) => says.includes(word) || says.includes(word.replace(/^(.{2,}?)(?:에서|으로|은|는|이|가|을|를|에|의|도|로)$/, '$1'));
    const show = match => {
      let found = 0;
      topics.forEach(({ topic, about, items }) => {
        let here = 0;
        items.forEach(({ item, says }) => {
          item.hidden = !match(about + says);
          if (!item.hidden) here += 1;
        });
        topic.hidden = here === 0;
        topic.querySelector('summary span').textContent = `질문 ${here}개`;
        found += here;
      });
      return found;
    };
    const search = () => {
      // 아직 다 쓰지 않은 글자(무ㄹ의 ㄹ)는 빼고 찾습니다.
      const words = box.value.toLowerCase().replace(/[^0-9a-z가-힣]+/g, ' ').split(' ').filter(Boolean);
      let found = show(says => words.every(word => has(says, word)));
      let near = false;
      if (found === 0 && words.length > 1) {
        found = show(says => words.some(word => word.length > 1 && has(says, word)));
        near = found > 0;
      }
      topics.forEach(({ topic }) => { topic.open = words.length > 0 && !topic.hidden; });
      document.querySelectorAll('.q-group').forEach(group => {
        group.hidden = !group.querySelector('.q-topic:not([hidden])');
      });
      jumps.forEach(jump => { jump.hidden = document.querySelector(jump.hash).hidden; });
      if (words.length === 0) status.textContent = '';
      else if (near) status.textContent = `적으신 말과 가까운 질문 ${found}개를 모았습니다.`;
      else if (found > 0) status.textContent = `질문 ${found}개를 찾았습니다.`;
      else status.textContent = '맞는 질문을 찾지 못했습니다. 더 짧은 말로 찾아보시거나 톡톡으로 물어봐 주세요.';
    };
    let timer;
    box.addEventListener('input', () => { clearTimeout(timer); timer = setTimeout(search, 200); });
    finder.addEventListener('submit', event => { event.preventDefault(); clearTimeout(timer); search(); box.blur(); });
    // /questions/?q=무릎 처럼 들어오면 그 말로 찾아 둡니다. 뒤로 돌아왔을 때 남아 있는 말도 다시 찾습니다.
    const asked = new URLSearchParams(window.location.search).get('q');
    if (asked) box.value = asked;
    window.addEventListener('pageshow', () => { if (box.value) search(); });
  }

  // 문단 주소(#faq 등)로 들어온 경우, 글꼴과 그림이 뜨면서 밀린 위치를 그 문단에 다시 맞춥니다.
  // 그사이 화면을 움직이셨다면 그대로 둡니다. 프로그램 탭은 위의 openTabFromHash가 맡습니다.
  const landing = document.getElementById(window.location.hash.slice(1));
  if (landing && landing.closest('main') && !landing.matches('.program-card-detail')) {
    let moved = false;
    ['wheel', 'touchstart', 'pointerdown', 'keydown'].forEach(type => {
      window.addEventListener(type, () => { moved = true; }, { once: true, passive: true });
    });
    const align = () => { if (!moved) landing.scrollIntoView({ behavior: 'instant' }); };
    align();
    window.addEventListener('load', () => {
      align();
      if (document.fonts) document.fonts.ready.then(align);
    });
  }

  // 5. 시설 사진 크게 보기
  const modalOverlay = document.getElementById('lightbox-modal');
  const modalCaption = document.getElementById('modal-caption');
  const modalClose = document.getElementById('modal-close');
  let modalImg = null;     // 처음 열 때 만듭니다
  let modalOpener = null;  // 닫은 뒤 돌아갈 자리

  function openModal(item) {
    const img = item.querySelector('img');
    const caption = item.querySelector('.gallery-caption');
    if (!img || !caption || !modalOverlay) return;
    if (!modalImg) {
      modalImg = new Image();
      modalImg.className = 'modal-img';
      modalCaption.before(modalImg);
    }
    modalImg.src = img.src;
    modalImg.alt = img.alt;
    modalCaption.textContent = caption.textContent;
    modalOverlay.classList.add('active');
    document.body.style.overflow = 'hidden';
    modalOpener = item.querySelector('.gallery-zoom-hint');
    modalClose.focus({ preventScroll: true });
  }

  function closeModal() {
    if (!modalOverlay || !modalOverlay.classList.contains('active')) return;
    modalOverlay.classList.remove('active');
    document.body.style.overflow = '';
    if (modalOpener) modalOpener.focus({ preventScroll: true });
  }

  document.querySelectorAll('.gallery-item').forEach(item => {
    item.addEventListener('click', () => openModal(item));
  });
  if (modalOverlay) {
    modalClose.addEventListener('click', closeModal);
    modalOverlay.addEventListener('click', (e) => {
      if (e.target === modalOverlay) closeModal();
    });
    // 열려 있는 동안 선택할 수 있는 것은 닫기 버튼 하나입니다.
    modalOverlay.addEventListener('keydown', (e) => {
      if (e.key === 'Tab') e.preventDefault();
    });
  }
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      closeModal();
      closeDrawer(e);
    }
  });

  // 6. FAQ Accordion
  const faqItems = document.querySelectorAll('.faq-item');
  faqItems.forEach((item, index) => {
    const question = item.querySelector('.faq-question');
    const answer = item.querySelector('.faq-answer');
    if (!question || !answer) return;

    // 첫 질문은 열어 둡니다.
    item.classList.toggle('active', index === 0);
    question.setAttribute('aria-expanded', String(index === 0));
    setFaqLinks(answer, index === 0);
    if (index === 0) answer.style.maxHeight = 'none';

    question.addEventListener('click', () => {
      const isOpen = item.classList.contains('active');
      faqItems.forEach(closeFaq);

      if (!isOpen) {
        item.classList.add('active');
        question.setAttribute('aria-expanded', 'true');
        setFaqLinks(answer, true);
        answer.style.maxHeight = answer.scrollHeight + 'px';
      }
    });

    // 다 열린 뒤에는 높이 제한을 풀어, 화면을 돌리거나 글자를 키워도 답이 잘리지 않게 합니다.
    answer.addEventListener('transitionend', (e) => {
      if (e.target === answer && e.propertyName === 'max-height' && item.classList.contains('active')) {
        answer.style.maxHeight = 'none';
      }
    });
  });

  function closeFaq(item) {
    const question = item.querySelector('.faq-question');
    const answer = item.querySelector('.faq-answer');
    if (!question || !answer || !item.classList.contains('active')) return;
    answer.style.maxHeight = answer.scrollHeight + 'px';
    void answer.offsetHeight; // 지금 높이에서부터 접히게
    item.classList.remove('active');
    question.setAttribute('aria-expanded', 'false');
    setFaqLinks(answer, false);
    answer.style.maxHeight = '';
  }

  // 닫힌 답 안의 링크는 키보드로 선택되지 않게 합니다. (글자는 그대로 읽힙니다)
  function setFaqLinks(answer, open) {
    answer.querySelectorAll('a').forEach(link => {
      if (open) link.removeAttribute('tabindex');
      else link.tabIndex = -1;
    });
  }

  // 글 끝의 '이 글 보내기': 휴대폰에서는 공유 창을 열고, 열 수 없는 곳에서는 주소를 복사합니다.
  const takeaway = document.querySelector('.note-takeaway');
  if (takeaway) {
    const label = '필요한 분께 이 글 보내기';
    const title = document.querySelector('h1').textContent.trim();
    const url = document.querySelector('link[rel="canonical"]').href;
    const shareBtn = document.createElement('button');
    shareBtn.type = 'button';
    shareBtn.className = 'note-share';
    shareBtn.setAttribute('aria-live', 'polite');
    shareBtn.textContent = label;
    shareBtn.addEventListener('click', async () => {
      if (navigator.share) {
        try {
          await navigator.share({ title, url });
          return;
        } catch (err) {
          if (err.name === 'AbortError') return; // 보내지 않고 창을 닫은 경우
        }
      }
      try {
        await navigator.clipboard.writeText(url);
        shareBtn.textContent = '주소를 복사했습니다. 대화창에 붙여 넣으세요';
        setTimeout(() => { shareBtn.textContent = label; }, 3500);
      } catch (err) {
        window.prompt('아래 주소를 복사해 보내 주세요', url);
      }
    });
    takeaway.appendChild(shareBtn);
  }

  // 7. Interactive Self-Checklist
  const checkItems = document.querySelectorAll('.check-item');
  const resultAlert = document.getElementById('check-result');

  checkItems.forEach(item => {
    item.addEventListener('click', () => {
      item.classList.toggle('selected');
      updateCheckResult();
    });
  });

  function updateCheckResult() {
    const selectedCount = document.querySelectorAll('.check-item.selected').length;
    if (resultAlert) {
      if (selectedCount > 0) {
        resultAlert.style.display = 'block';
        resultAlert.innerHTML = `
          <strong>💡 체크 결과 (${selectedCount}개 항목 해당):</strong><br>
          운동을 시작하기 어렵거나 불편함이 있다면,
          먼저 <strong>1:1 움직임 평가</strong>로 현재 상태를 함께 확인해 보세요.
        `;
      } else {
        resultAlert.style.display = 'none';
      }
    }
  }

  // 8. Consultation Form Submission (Google Sheets + Email Real-time Notification)
  const consultForm = document.getElementById('consult-form');
  const consultFeedback = document.getElementById('consult-feedback');
  const submitBtn = document.getElementById('consult-submit-btn');

  if (consultForm) {
    // 휴대폰 자동 완성이 +82 10-1234-5678처럼 채우면 010-1234-5678로 바꿉니다.
    const phoneField = document.getElementById('client-phone');
    if (phoneField) {
      const toLocalPhone = () => {
        const local = phoneField.value.replace(/^\s*(?:\+|00)?82[\s-]*0?(?=\d[\d\s-]{7,}$)/, '0');
        if (local !== phoneField.value) phoneField.value = local;
      };
      phoneField.addEventListener('input', toLocalPhone);
      phoneField.addEventListener('change', toLocalPhone);
    }

    // 결과 안내를 화면 읽기 프로그램도 읽을 수 있게 합니다. (내용이 없을 때는 자리를 차지하지 않습니다)
    if (consultFeedback) {
      consultFeedback.setAttribute('role', 'status');
      consultFeedback.style.display = 'block';
    }

    consultForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      if (submitBtn && submitBtn.disabled) return; // 보내는 중에는 다시 보내지 않습니다.
      const nameInput = document.getElementById('client-name');
      const phoneInput = document.getElementById('client-phone');
      const interestInput = document.getElementById('client-interest');
      const timeInput = document.getElementById('client-time');
      const sourceInput = document.getElementById('client-source');
      const msgInput = document.getElementById('client-message');
      const websiteInput = document.getElementById('client-website');
      const consentInput = document.getElementById('client-consent');

      if (consentInput && !consentInput.checked) {
        alert('개인정보 수집·이용에 동의해 주셔야 상담 신청이 가능합니다.');
        consentInput.focus();
        return;
      }

      const payload = {
        name: nameInput ? nameInput.value.trim() : '',
        phone: phoneInput ? phoneInput.value.trim() : '',
        interest: interestInput ? interestInput.value : '',
        time: timeInput ? timeInput.value : '',
        source: sourceInput ? sourceInput.value : '',
        message: msgInput ? msgInput.value.trim() : '',
        website: websiteInput ? websiteInput.value : '',
        consent: consentInput ? consentInput.checked : false
      };
      const safeName = escapeHtml(payload.name);
      const safePhone = escapeHtml(payload.phone);

      const originalBtnText = submitBtn ? submitBtn.innerHTML : '1:1 방문 상담 신청하기';
      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.innerHTML = '상담 신청 접수 중...';
      }

      try {
        // 구글 스프레드시트 저장 + 운영자 이메일 알림. 서버가 성공이라고 답한 경우에만 접수 완료로 안내합니다.
        let accepted = false;
        let failNotice = '';
        if (GOOGLE_SCRIPT_URL.startsWith('https://script.google.com/')) {
          failNotice = '온라인 접수가 완료되지 않았습니다.';
          try {
            const response = await fetch(GOOGLE_SCRIPT_URL, {
              method: 'POST',
              headers: {
                'Content-Type': 'text/plain;charset=utf-8'
              },
              body: JSON.stringify(payload)
            });
            const result = await response.json();
            accepted = result.status === 'success';
            if (!accepted && result.message) failNotice = result.message;
          } catch (err) {
            console.warn('상담 접수 응답을 확인하지 못했습니다:', err);
          }
        }

        if (accepted) {
          if (consultFeedback) {
            consultFeedback.innerHTML = `
              <div style="background: #FBF7EC; border: 1px solid #C9A84C; border-radius: 10px; padding: 18px 20px; margin-top: 16px; color: #2B2724; font-size: 13.5px; line-height: 1.7;">
                <strong style="color: #8A6D1F; font-size: 14.5px;">✓ ${safeName}님의 1:1 방문 상담 신청이 정상 접수되었습니다.</strong><br>
                남겨주신 연락처(<strong>${safePhone}</strong>)로 빠르게 안내 연락드리겠습니다.
              </div>
            `;
          } else {
            alert(`[소마플로우] ${payload.name}님의 1:1 방문 상담 신청이 정상 접수되었습니다.\n남겨주신 연락처(${payload.phone})로 빠르게 연락드리겠습니다.`);
          }
          consultForm.reset();
        } else {
          // 자동 접수 미설정 또는 실패 시: 신청 내용을 복사해 톡톡으로 보내도록 안내
          const summary = `[소마플로우 1:1 상담 신청]\n- 성함: ${payload.name}\n- 연락처: ${payload.phone}\n- 관심 프로그램: ${payload.interest}\n- 희망 시간대: ${payload.time}\n- 알게 된 경로: ${payload.source || '미선택'}\n- 문의내용: ${payload.message || '없음'}`;
          let copied = false;
          if (navigator.clipboard && navigator.clipboard.writeText) {
            copied = await navigator.clipboard.writeText(summary).then(() => true, () => false);
          }

          if (consultFeedback) {
            const heading = copied
              ? '신청 내용을 복사했습니다. 톡톡으로 보내주시면 접수됩니다.'
              : '아래 신청 내용을 복사해 톡톡으로 보내주시면 접수됩니다.';
            const guide = copied
              ? '아래 버튼으로 네이버 톡톡 상담창을 열고, 입력란에 붙여넣어 전송해 주세요.'
              : `<span style="display: block; white-space: pre-wrap; user-select: all; -webkit-user-select: all; background: #FFFFFF; border: 1px solid #E6DECE; border-radius: 8px; padding: 12px 14px; margin-top: 10px;">${escapeHtml(summary)}</span>`;
            consultFeedback.innerHTML = `
              <div style="background: #FBF7EC; border: 1px solid #C9A84C; border-radius: 10px; padding: 18px 20px; margin-top: 16px; color: #2B2724; font-size: 13.5px; line-height: 1.7;">
                ${failNotice ? `<span style="display: block; margin-bottom: 6px;">${escapeHtml(failNotice)}</span>` : ''}
                <strong style="color: #8A6D1F; font-size: 14.5px;">${heading}</strong><br>
                ${guide}
                <a href="https://talk.naver.com/ct/ws6eq0p?frm=mnmb&frm=nmb_detail#nafullscreen" target="_blank" rel="noopener noreferrer" class="btn btn-ink btn-sm" style="display: flex; width: fit-content; margin-top: 12px;">
                  네이버 톡톡 상담창 열기 ›
                </a>
              </div>
            `;
          }
          // 아직 전송 전이므로 입력 내용은 지우지 않고 남겨둡니다.
        }
      } catch (err) {
        alert('일시적인 네트워크 오류가 발생했습니다. 상단의 [네이버 톡톡] 버튼을 이용해 문의해 주세요.');
      } finally {
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.innerHTML = originalBtnText;
        }
        // 결과 안내가 화면 아래나 톡톡 버튼 뒤에 가려지지 않게 가운데로 옮깁니다.
        if (consultFeedback && consultFeedback.innerHTML) consultFeedback.scrollIntoView({ block: 'center' });
      }
    });
  }
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initSomaflow);
} else {
  initSomaflow();
}
