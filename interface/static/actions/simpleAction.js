function createFallingBill() {
  const rainContainer = document.querySelector(".rain");

  // 현재 화면에 있는 돈다발 개수 제한 (최대 30개)
  const maxBills = 10;
  const currentBills = rainContainer.querySelectorAll(".bill1").length;
  if (currentBills >= maxBills) {
    return; // 돈다발 개수가 최대치를 넘으면 생성하지 않음
  }

  // SVG 요소 생성
  const bill = document.createElement("div");
  bill.classList.add("bill1");

  // 랜덤 위치 설정
  const leftPosition = Math.random() * 90;
  bill.style.left = leftPosition + "%";

  // 랜덤 애니메이션 시간 설정
  const randomDuration = Math.random() * 3 + 8;
  bill.style.animationDuration = randomDuration + "s";

  // SVG 내용
  bill.innerHTML = `
    <svg version="1.1" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 500">
      <style type="text/css">
        .st6 { fill: #9BC53D; }
        .st7 { fill: #CBF94E; }
      </style>
      <g id="Dollar2">
        <path class="st6" d="M123.292,311.847C93.177,384.133,54.058,448.486,11.467,462.43c-2.924,0.958-2.389,5.256,0.659,5.675
          l211.598,29.108c48.287,7.567,88.685-57.076,121.128-135.503c-23.415,12.997-51.756,20.857-82.408,21.419
          C199.882,384.276,145.91,354.666,123.292,311.847z"/>
        <path class="st6" d="M495.837,58.734L297.579,32.363c-55.261-7.302-93.015,60.104-123.383,138.958
          c23.717-13.529,52.609-21.775,83.956-22.349c61.397-1.125,114.616,27.332,137.955,68.864
          c25.71-72.285,55.844-139.012,100.041-153.327C499.242,63.505,499.06,59.163,495.837,58.734z"/>
      </g>
      <g id="Dollar1">
        <path class="st7" d="M258.153,148.971c-31.347,0.575-60.239,8.821-83.956,22.349c-9.864,25.612-18.959,52.42-27.608,78.283
          c-6.943,20.759-14.779,41.801-23.296,62.244c22.618,42.818,76.59,72.429,139.152,71.282c30.652-0.562,58.992-8.422,82.408-21.419
          c10.828-26.171,20.768-53.877,29.821-80.947c6.922-20.698,14.004-42.034,21.435-62.929
          C372.769,176.302,319.549,147.846,258.153,148.971z"/>
      </g>
    </svg>
  `;

  // 컨테이너에 추가
  rainContainer.appendChild(bill);

  // 애니메이션이 끝난 후 요소 제거
  bill.addEventListener("animationend", () => {
    bill.remove();
  });
}

// 일정 시간마다 돈이 떨어지도록 설정 (3초마다 새로운 돈 생성)
setInterval(createFallingBill, 3000);
