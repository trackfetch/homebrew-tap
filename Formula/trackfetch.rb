class Trackfetch < Formula
  desc "Build an offline music library from a text list"
  homepage "https://github.com/trackfetch/trackfetch"
  license "GPL-3.0-or-later"

  on_macos do
    on_arm do
      url "https://github.com/trackfetch/trackfetch/releases/download/v2.5.0/trackfetch-macos-arm64.tar.gz"
      sha256 "05c9a75ad1c294f86a059b9ec349436a9f97eb488921c654a0f38d6e55baf59f"
    end
    on_intel do
      url "https://github.com/trackfetch/trackfetch/releases/download/v2.5.0/trackfetch-macos-x86_64.tar.gz"
      sha256 "7aa353095081edf51faba5699b39627f3ba1c82059e99beb22c19940cb84fb2a"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/trackfetch/trackfetch/releases/download/v2.5.0/trackfetch-linux-arm64.tar.gz"
      sha256 "83f239dbd1d6c491c96d2f5446b1b456714d76459f0584cbfec444e375cff39f"
    end
    on_intel do
      url "https://github.com/trackfetch/trackfetch/releases/download/v2.5.0/trackfetch-linux-x86_64.tar.gz"
      sha256 "7255e72cc907c595a61a71ca10a92550a698770b62eeaa033cbb1b2257547934"
    end
  end

  def install
    # The release is a PyInstaller directory, not a single binary. Keep its
    # _internal and tools directories beside the executable.
    libexec.install Dir["*"]
    bin.install_symlink libexec/"trackfetch"
  end

  test do
    assert_match "trackfetch #{version}", shell_output("#{bin}/trackfetch --version")
    assert_match "usage: trackfetch", shell_output("#{bin}/trackfetch --help")
    %w[ffmpeg ffprobe deno yt-dlp].each do |tool|
      assert_predicate libexec/"tools"/tool, :exist?
    end
    assert_match "ffmpeg version", shell_output("#{libexec}/tools/ffmpeg -version")
    assert_match "ffprobe version", shell_output("#{libexec}/tools/ffprobe -version")
    assert_match "deno", shell_output("#{libexec}/tools/deno --version")
    assert_match(/\d+\.\d+/, shell_output("#{libexec}/tools/yt-dlp --version"))
  end
end
